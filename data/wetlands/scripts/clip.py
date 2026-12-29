import geopandas as gpd,pandas as pd,sys,glob
X='/root/dl/x/' if __import__('os').path.exists('/root/dl/x') else '/root/dl/x/'
O='/root/w/out/'
import json;T=json.load(open('/root/w/d3.json'))
t=gpd.read_file(X+'townssurvey_shp/TOWNSSURVEY_POLYM.shp');t=t[t.TOWN.isin(T)][['TOWN','AREA_SQMI','geometry']]
name=sys.argv[1]
if name=='towns':
    print(len(T),len(t),set(T)-set(t.TOWN));t.geometry=t.buffer(0);t.to_file(O+'towns.gpkg');sys.exit()
B=tuple(t.total_bounds+[-3000,-3000,3000,3000])
S={'dep':'wetlandsdep_poly/wetlandsdep_poly/WETLANDSDEP_POLY','chg':'wetchange_poly/WETCHANGE_POLY','nwi':'nwi/NWI_POLY','nwimeta':'nwi/NWI_POLY_METADATA','surf':'surfgeo24k/SURFGEO24K_MAPUNIT_POLY','surfov':'surfgeo24k/SURFGEO24K_OVERLAY_POLY','lu':'landuse_poly/LANDUSE_POLY','hyd':'hydro25k/HYDRO25K_POLY','soil':'Soils_MassGIS_SHP/SOILS_MUPOLYGON_TOP20','spec':'Soils_MassGIS_SHP/SOILS_SPECFEAT_PT','adhc':'wetlandsdep_adhc_poly/WETLANDSDEP_ADHC_POLY','areas':'Soils_MassGIS_SHP/SOILS_SURVEY_AREAS_POLY'}
g=gpd.read_file(X+S[name]+'.shp',bbox=B,engine='pyogrio');u=t.union_all().buffer(2000)
g=g[g.intersects(u)].copy();g.to_file(O+name+'.gpkg')
print('##',name,len(g))
C={'dep':['WETCODE','IT_VALDESC'],'chg':['CHGTYPE','IT_VALDESC','PHOTOYEAR','DETECTYEAR'],'nwi':['WET_TYPE'],'nwimeta':['PROJECT_NA','IMAGE_YR','ALL_SCALES'],'surf':['MAPUNIT','LABEL'],'surfov':['TYPE','LABEL'],'hyd':['POLY_CODE'],'soil':['HYDRCRATNG','DRAINCLASS'],'spec':['LABEL'],'areas':['AREASYMBOL','SURVEY_ARE','STATUS_DES'],'lu':['LU21_1971'],'adhc':['LABEL']}
for c in C[name]: print(g[c].value_counts(dropna=False).head(45).to_dict())
if name=='soil': print(g[(g.DRAINCLASS.isna())|g.MUNAME.str.contains('Urban|Udorth|fill|made',case=False,na=False)].groupby('MUNAME').SHAPE_Area.sum().div(1e6).sort_values(ascending=False).head(40))
