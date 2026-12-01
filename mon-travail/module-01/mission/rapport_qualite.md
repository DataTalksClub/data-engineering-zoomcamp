doc# Rapport de qualité — DATA-142

## Périmètre

- Table source : `yellow_taxi_trips`
- Volume brut : 1 369 765 lignes
- Périmètre demandé : départ entre le 1er janvier 2021 inclus et le 1er février 2021 exclu
- Table source conservée sans `DELETE` ni `UPDATE`
- Résultat exposé via les vues `trajets_qualite` et `trajets_propres`

## Décisions de nettoyage

| Règle | Décision | Justification | Motif / nombre de lignes |
|---|---|---|---:|
| Départ hors janvier | Exclure | Le ticket vise uniquement janvier 2021 | `hors_periode` : 24 |
| Arrivée avant ou égale au départ | Exclure | Une durée négative ou nulle n'est pas un trajet valide | `duree_nulle_ou_negative` : 6 557 |
| Durée supérieure à 3 heures | Exclure | Seuil explicite utilisé pour isoler les durées excessives | `duree_sup_3h` : 2 503 |
| `fare_amount` ou `total_amount` <= 0 | Exclure | Montant nul ou négatif ; les annulations restent signalées, pas transformées | `montant_nul_ou_negatif` : 7 327 |
| Distance <= 0 | Exclure | Une distance de trajet doit être positive | `distance_nulle` : 18 293 |
| Vitesse supérieure à 100 mph | Exclure | Seuil explicite appliqué aux trajets avec une durée positive | `vitesse_sup_100mph` : 1 538 |

Une ligne ne reçoit que le premier motif correspondant. Le nombre final de lignes propres est donc 1 333 523.

## Profil réalisé

- 19 952 lignes ont une distance égale à zéro.
- 55 lignes dépassent 100 miles ; le maximum observé est 263 163,28 miles.
- 6 557 lignes ont une arrivée avant ou égale au départ.
- 2 506 lignes durent plus de 3 heures.
- 5 lignes durent plus de 24 heures.
- `fare_amount` vaut jusqu'à 6960,50 $, avec 6 769 valeurs négatives et 642 valeurs nulles.
- Les valeurs négatives sont concentrées sur plusieurs types de paiement ; elles correspondent en partie à des annulations ou litiges et ne sont pas transformées sans identifiant de course.
- Les vues conservent toutes les lignes brutes et leur motif éventuel.

## Réponses à Nadia

Sur la table propre :

- Chiffre d'affaires total de janvier : 23 313 785,41 $
- Zone de départ n°1 : JFK Airport
- Pourboire moyen : 2,65 $ pour les paiements par carte
- Trajet le plus fréquent : Upper East Side South -> Upper East Side North, 11 751 trajets

Comparaison avec les données brutes de janvier : le chiffre d'affaires brut est 23 935 386,96 $, soit une baisse de 2,6 % après nettoyage.

## Limites

- Le dictionnaire indique que les pourboires en espèces ne sont pas enregistrés : la moyenne a donc été limitée aux paiements par carte.
- Les 98 352 lignes sans codes fournisseur, passager, tarif, paiement ou stockage restent à confirmer avec le fournisseur.
- Le champ `total_amount` ne correspond pas toujours à la somme de ses composantes.
- Les valeurs `264` et `265` sont utilisées pour représenter des zones inconnues.
