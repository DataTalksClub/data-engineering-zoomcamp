-- Mission DATA-142 : qualité des taxis jaunes de janvier 2021
-- Table source : yellow_taxi_trips
-- Règle : aucune modification de la table source

BEGIN;

-- 1. Vue qualité : chaque ligne reçoit son premier motif de rejet.
-- NULL dans motif_rejet signifie que la ligne est conservée.
CREATE OR REPLACE VIEW trajets_qualite AS
SELECT
    t.*,
    extract(epoch FROM tpep_dropoff_datetime - tpep_pickup_datetime) / 60.0 AS duree_min,
    CASE
        WHEN tpep_pickup_datetime < TIMESTAMP '2021-01-01'
          OR tpep_pickup_datetime >= TIMESTAMP '2021-02-01'
            THEN 'hors_periode'
        WHEN tpep_dropoff_datetime <= tpep_pickup_datetime
            THEN 'duree_nulle_ou_negative'
        WHEN tpep_dropoff_datetime - tpep_pickup_datetime > INTERVAL '3 hours'
            THEN 'duree_sup_3h'
        WHEN fare_amount <= 0 OR total_amount <= 0
            THEN 'montant_nul_ou_negatif'
        WHEN trip_distance <= 0
            THEN 'distance_nulle'
        WHEN trip_distance / NULLIF(
            extract(epoch FROM tpep_dropoff_datetime - tpep_pickup_datetime) / 3600.0,
            0
        ) > 100
            THEN 'vitesse_sup_100mph'
        ELSE NULL
    END AS motif_rejet
FROM yellow_taxi_trips t;

-- 2. Vue propre : seules les lignes sans motif sont conservées.
CREATE OR REPLACE VIEW trajets_propres AS
SELECT *
FROM trajets_qualite
WHERE motif_rejet IS NULL;

COMMIT;


-- ============================================
-- Profilage et contrôles
-- ============================================

-- Volume source attendu : 1 369 765
SELECT count(*) AS lignes_source
FROM yellow_taxi_trips;

-- Contrôle bilan : propre + rejetée = source
SELECT
    (SELECT count(*) FROM trajets_propres) AS lignes_propres,
    (SELECT count(*) FROM trajets_qualite WHERE motif_rejet IS NOT NULL) AS lignes_ecartees,
    (SELECT count(*) FROM trajets_qualite) AS lignes_total,
    (SELECT count(*) FROM trajets_propres)
      + (SELECT count(*) FROM trajets_qualite WHERE motif_rejet IS NOT NULL)
      AS propre_plus_ecartees;

-- Rapport de rejet, réplicable
SELECT
    coalesce(motif_rejet, 'propre') AS motif,
    count(*) AS lignes
FROM trajets_qualite
GROUP BY motif_rejet
ORDER BY lignes DESC;

-- Profil des dates
SELECT
    min(tpep_pickup_datetime) AS premier_depart,
    max(tpep_pickup_datetime) AS dernier_depart,
    min(tpep_dropoff_datetime) AS premiere_arrivee,
    max(tpep_dropoff_datetime) AS derniere_arrivee
FROM yellow_taxi_trips;

-- Profil par mois de départ
SELECT
    date_trunc('month', tpep_pickup_datetime) AS mois_depart,
    count(*) AS nombre_trajets
FROM yellow_taxi_trips
GROUP BY date_trunc('month', tpep_pickup_datetime)
ORDER BY mois_depart;

-- Arrivées avant ou égales au départ
SELECT
    count(*) FILTER (
        WHERE tpep_dropoff_datetime < tpep_pickup_datetime
    ) AS arrivee_avant_depart,
    count(*) FILTER (
        WHERE tpep_dropoff_datetime = tpep_pickup_datetime
    ) AS duree_exactement_nulle
FROM yellow_taxi_trips;

-- Trajets longs
SELECT
    count(*) FILTER (
        WHERE tpep_dropoff_datetime - tpep_pickup_datetime > INTERVAL '3 hours'
    ) AS durees_sup_3h,
    count(*) FILTER (
        WHERE tpep_dropoff_datetime - tpep_pickup_datetime > INTERVAL '24 hours'
    ) AS durees_sup_24h
FROM yellow_taxi_trips;

-- Profil des distances
SELECT
    min(trip_distance) AS distance_min,
    max(trip_distance) AS distance_max,
    count(*) FILTER (WHERE trip_distance = 0) AS distance_nulle,
    count(*) FILTER (WHERE trip_distance < 0) AS distance_negative,
    count(*) FILTER (WHERE trip_distance > 100) AS distances_sup_100
FROM yellow_taxi_trips;

-- Profil de fare_amount
SELECT
    min(fare_amount) AS prix_min,
    max(fare_amount) AS prix_max,
    count(*) FILTER (WHERE fare_amount < 0) AS prix_negatif,
    count(*) FILTER (WHERE fare_amount = 0) AS prix_nul,
    count(*) FILTER (WHERE fare_amount > 500) AS prix_sup_500
FROM yellow_taxi_trips;

-- Montants négatifs par payment_type
SELECT
    "payment_type",
    count(*) AS nombre_trajets
FROM yellow_taxi_trips
WHERE fare_amount < 0
GROUP BY "payment_type"
ORDER BY "payment_type";


-- ============================================
-- Réponses à Nadia
-- ============================================

-- Chiffre d'affaires total de janvier sur les trajets propres
SELECT
    round(sum(total_amount)::numeric, 2) AS ca_total,
    count(*) AS trajets
FROM trajets_propres;

-- Zone de départ qui rapporte le plus
SELECT
    z."Zone",
    z."Borough",
    round(sum(t.total_amount)::numeric, 2) AS ca
FROM trajets_propres t
JOIN zones z ON t."PULocationID" = z."LocationID"
GROUP BY z."Zone", z."Borough"
ORDER BY ca DESC
LIMIT 5;

-- Pourboire moyen : paiements par carte uniquement
SELECT
    round(avg(tip_amount)::numeric, 2) AS pourboire_moyen_carte
FROM trajets_propres
WHERE "payment_type" = 1;

-- Trajet le plus fréquent entre deux zones différentes
SELECT
    z_depart."Zone" AS zone_depart,
    z_arrivee."Zone" AS zone_arrivee,
    count(*) AS nombre_trajets
FROM trajets_propres t
JOIN zones z_depart ON t."PULocationID" = z_depart."LocationID"
JOIN zones z_arrivee ON t."DOLocationID" = z_arrivee."LocationID"
WHERE t."PULocationID" <> t."DOLocationID"
GROUP BY z_depart."Zone", z_arrivee."Zone"
ORDER BY nombre_trajets DESC
LIMIT 3;