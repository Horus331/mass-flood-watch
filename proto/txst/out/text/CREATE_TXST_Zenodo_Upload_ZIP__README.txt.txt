COASTAL FLOODING AND ROAD NETWORK PERFORMANCE IN GALVESTON COUNTY, TEXAS: DATA AND CODE
======================================================================================

Data and code for the project "Identification of Unprecedented Coastal Flooding
Hotspots for Highway Network Durability and Social Justice" at Texas State University.

Authors:    Md Shah Mominul Islam Momin, Eunsang Cho (ORCID 0000-0003-1841-6939),
            Eunsaem Cho, Subasish Das (ORCID 0000-0002-1671-2753)
Funding:    U.S. Department of Transportation, CREATE University Transportation Center,
            Contract No. 69A3552348330
Study area: Galveston County, Texas
Contact:    Eunsang Cho, Texas State University (eunsang.cho@txstate.edu)
License:    CC BY 4.0


WHAT WE DID
-----------
1. Built flood depth maps for Galveston County with HEC-HMS and HEC-RAS 2D, using
   design rainfall (NOAA Atlas 14) and storm surge (NOAA tide gauges).
2. Extracted the flood depth on each road link and reduced its speed and capacity
   based on that depth.
3. Ran an AM peak traffic assignment in PTV Visum (186 zones) for each flood scenario.
4. Compared travel time, distance and congestion with the no-flood case to find the
   roads and zones most affected.


SCENARIOS
---------
Scenario name      Flood depth map      Rainfall    Storm surge
(in result files)
nonflood           none                 none        none
5year              5yr_compound.tif     5-year      5-year
10year             Depth_S1.tif         10-year     10-year
50year             Depth_S3.tif         50-year     50-year
100year            Depth_S5.tif         100-year    100-year
10year_rainfall    10yr_rainfall.tif    10-year     none (tide only)
10year_surge       10yr_surge.tif       none        10-year


FOLDERS (one .zip file each)
----------------------------
01_Study_Area               County boundary, projection file and study area maps.
02_Flood_Model_Inputs       Land cover, soil and Curve Number grids; NOAA Atlas 14
                            design rainfall; Hurricane Ike rainfall; storm surge
                            boundary conditions at Eagle Point (HEC-DSS files) and
                            Pier 21 water level analysis, with the R and Python code used.
03_Flood_Depth_on_Roads     The six flood depth maps, the road shapefile, the code that
                            extracts flood depth for each road link and computes reduced
                            speed and capacity, and flood depth figures.
04_Travel_Demand            EPA Smart Location Database data for the county, trip
                            generation and distribution, and the AM peak
                            origin-destination matrix used in Visum.
05_VISUM_Traffic_Results    Visum version files (.ver) for the 7 scenarios, link results
                            (Link_*.csv), zone-to-zone results exported from Visum
                            (DIS = distance, TTC = travel time, VPC), and figures.
06_Validation_Hurricane_Ike Simulated Hurricane Ike flooding compared with observed
                            high water marks.


NOTES
-----
- Coordinate system: WGS 84 / UTM zone 15N (EPSG:32615).
- Flood depth maps: GeoTIFF, 3 m cells, depth in metres, NoData = -9999.
- Run each notebook or R script from its own folder. Its input files are in the same folder.
- Software: Python 3 (Jupyter), R, HEC-HMS, HEC-RAS 6.6, PTV Visum (licence needed to
  open .ver files), and any GIS software (ArcGIS Pro or QGIS).


DATA SOURCES
------------
- NOAA Atlas 14 precipitation frequency: https://hdsc.nws.noaa.gov/pfds/
- NOAA tide gauges, Galveston Pier 21 (8771450) and Eagle Point (8771013):
  https://tidesandcurrents.noaa.gov/
- USGS 3D Elevation Program: https://www.usgs.gov/3d-elevation-program
- NLCD land cover: https://www.mrlc.gov/data
- USDA NRCS gSSURGO soils:
  https://www.nrcs.usda.gov/resources/data-and-reports/gridded-soil-survey-geographic-gssurgo-database
- US EPA Smart Location Database: https://www.epa.gov/smartgrowth/smart-location-mapping
- TxDOT Roadway Inventory: https://www.txdot.gov/data-maps/roadway-inventory.html
