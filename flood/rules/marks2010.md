# Flood heights of March 2010: rules written 17:35Z, 25 Dec 2026, before the new model ran any 2010 hour
Marks: 67 high-water marks surveyed by USGS (Zarriello and Bent 2010, doi 10.3133/ofr20101315), Sudbury 33, Nashua 16, Assabet 13, Charles 3, Otter 2, heights in NAVD88.
Storms: 12 to 18 March and 28 March to 3 April 2010, 132 hours each, AORC rain, soil from 60 days before, snow by the model's own simple rule.
Model: experiments/rivers.yaml, that is the base with rivers coming in from the basins above. 26 basins in 5 river systems, each after the ones above it. No setting is changed for this.
At each mark: the highest level of the two storms among squares within 60 m that held 10 cm of water or more. If none did, the mark is counted as dry and shown.
Shown: middle and mean error (model minus mark), mean absolute error, share within 0.5 m, by river, and the same for the old model (62 marks: mean error -1.23 m, mean absolute error 1.49 m, 21 % within 0.5 m; it had no river water from above) and for a do-nothing guess, the lowest lidar ground within 60 m.
Passed if the mean absolute error is below 1.0 m and below both of those.
Known limits: flood-control dams and reservoirs are cut open where a brook line passes, so they hold back nothing; water already in the river before the storm is only what the lidar surface shows; 20 m squares.
