# Facts, Dimensions, and Grain

## Overview

Good analytical models start with a clear grain. In this lesson, you apply dimensional modeling to the 2026 NYC Taxi dataset so metrics stay accurate and easy to query.

## Topics Covered

- Defining the exact grain of a model (one row per trip, one row per zone, one row per day)
- Designing fact tables (`fct_trips`) and dimension tables (`dim_zones`)
- Preventing double-counting and fan-out joins
- Handling surrogate keys and slowly changing attributes
