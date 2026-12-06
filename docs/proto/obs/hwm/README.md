# USGS high-water marks (P5 d-hwm): not fetched

6 Dec 2026: the USGS STN web service (`stn.wim.usgs.gov/STNServices/HWMs/FilteredHWMs.json`) answered **HTTP 403** to the GitHub runner,
so no high-water marks were retrieved. The empty files from that run were removed (they would read as "no marks", which is not known).
Not worked around. If the marks are wanted, they can be downloaded by hand from the STN Data Portal (https://stn.wim.usgs.gov/STNDataPortal)
for Massachusetts and placed here; USGS already said none were surveyed for Sept 2023.
