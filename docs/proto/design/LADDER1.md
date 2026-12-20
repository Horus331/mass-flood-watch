# LADDER1: District 3 roads across the Atlas 14 return periods (proto/design_rank.py)

Deployed model, 24-hour Atlas 14 storms, point rainfall (no areal reduction). Rules in PREREG_LADDER1.md. Ranks roads; decides nothing.

Status: the 10- and 100-year tiles come from the design_v2 commit (design_v1b), and they match the older runs byte for byte, so commit drift is ruled out. The only break over 2 % (2 -> 10 years, 2 of 52 roads: Route 62 Berlin, segments 347 and 52104) is a short spike in the 2-year run: those roads stay over 30 cm for 0.5 h at 2 years, 0 h at 10 years, then 10-12 h from 25 years up. Every step from 10 years up has 0 breaks.

| return period | roads at the red line | deeper than 30 cm | first reach the red line here |
|---|---|---|---|
| 2-yr | 52 | 52 | 52 |
| 10-yr | 692 | 692 | 642 |
| 25-yr | 1342 | 1342 | 648 |
| 50-yr | 1857 | 1857 | 515 |
| 100-yr | 2364 | 2364 | 507 |
| 200-yr | 2907 | 2907 | 543 |
| 500-yr | 3551 | 3551 | 644 |

Monotonicity (roads at the red line in the lower storm that drop off in the next rarer one; should be near 0):

- 2->10: 2 of 52 (3.9%)
- 10->25: 0 of 692 (0.0%)
- 25->50: 0 of 1342 (0.0%)
- 50->100: 0 of 1857 (0.0%)
- 100->200: 0 of 2364 (0.0%)
- 200->500: 0 of 2907 (0.0%)

## The 25 roads that reach the red line in the most frequent storm

| road | town | red line from | 30 cm from |
|---|---|---|---|
|  | Oxford | 2-yr | 2-yr |
| Chasm Loop Trail | Sutton | 2-yr | 2-yr |
| Cambridge Street | Worcester | 2-yr | 2-yr |
|  | Southbridge | 2-yr | 2-yr |
| Martin Luther King Jr Boulevard | Worcester | 2-yr | 2-yr |
| Kansas Street | Worcester | 2-yr | 2-yr |
| Ash Street | Clinton | 2-yr | 2-yr |
|  | Framingham | 2-yr | 2-yr |
|  | Blackstone | 2-yr | 2-yr |
| Millbury Street | Grafton | 2-yr | 2-yr |
| Pine Grove Avenue | Bellingham | 2-yr | 2-yr |
| Bellingham Street | Mendon | 2-yr | 2-yr |
| Paine Street | Bellingham | 2-yr | 2-yr |
| Ash Street | Clinton | 2-yr | 2-yr |
| Rogerson Crossing | Uxbridge | 2-yr | 2-yr |
| Route 117 | Lancaster | 2-yr | 2-yr |
| Cemetery Street | Mendon | 2-yr | 2-yr |
| East Park Terrace | Worcester | 2-yr | 2-yr |
| Wrentham Road | Bellingham | 2-yr | 2-yr |
| Auburn Street | Auburn | 2-yr | 2-yr |
| Coolidge Road | Worcester | 2-yr | 2-yr |
| Shrewsbury Street | Worcester | 2-yr | 2-yr |
| Southgate Street | Worcester | 2-yr | 2-yr |
| Shrewsbury Street | Worcester | 2-yr | 2-yr |
| Fantasia Drive | Worcester | 2-yr | 2-yr |
