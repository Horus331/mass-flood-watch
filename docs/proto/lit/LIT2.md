# LIT2 test D results: bridge and culvert condition (NBI) as a multiplier

Pre-registration: `PREREG_LIT2.md`. Deployed held-out runs, read only. No model change.

The pre-registered check did not pass exactly, so every comparison below is against this re-read of the deployed model, on the same sites: aug2026 scores 1 site more here (written record AUG2026-X01 matches road segment 22328 within 30 m on the catalogue road geometry, which the deployed run scored as a miss), and sep2018 has 2 more road segments here (3097 vs 3095; same hits). Official deployed figures stay 23/98 and 33/123.

## published (98 sites)

- Roads with an NBI structure over water within 60 m: 3397 (storm-summed); with one or more flags: 1326; flood sites touching them: 20 and 10.
- Static H×V×C: 31.6 % -> 33.7 % with the NBI multiplier (95 % interval of the difference -2.5 to +6.7 points).
- Model: 24.5 % -> 24.5 % (95 % interval +0.0 to +0.0 points).

## published + written records (123 sites)

- Roads with an NBI structure over water within 60 m: 3397 (storm-summed); with one or more flags: 1326; flood sites touching them: 23 and 12.
- Static H×V×C: 29.3 % -> 30.9 % with the NBI multiplier (95 % interval of the difference -2.0 to +5.4 points).
- Model: 27.6 % -> 27.6 % (95 % interval +0.0 to +0.0 points).

