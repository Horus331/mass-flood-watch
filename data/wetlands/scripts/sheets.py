import pandas as pd,geopandas as gpd
from shapely import wkt
d=pd.read_csv('/root/dl/ht/historicaltopo.csv',low_memory=False);d=d[d.date_on_map<1956]
t=gpd.read_file('/root/w/out/towns.gpkg');T=t.to_crs(4326);b=T.total_bounds
d=d[(d.westbc<b[2])&(d.eastbc>b[0])&(d.southbc<b[3])&(d.northbc>b[1])].copy()
g=gpd.GeoDataFrame(d,geometry=[wkt.loads(x) for x in d.geom_wkt],crs=4269).to_crs(26986);g=g[g.intersects(t.union_all().buffer(-50))]
g.drop(columns='geom_wkt').to_pickle('/root/w/out/sheets.pkl')
print(len(g));print(g.groupby(['map_scale','date_on_map']).size().to_string())
q=g[(g.map_scale==62500)&(g.date_on_map<1905)].sort_values(['map_name','date_on_map','imprint_year']);print(q[['scan_id','map_name','primary_state','date_on_map','imprint_year','survey_year','print_releases','variations','product_filesize']].to_string())
