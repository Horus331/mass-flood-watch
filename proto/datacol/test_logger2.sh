set -x
D=docs/proto/datacol/logger_test; rm -rf $D; mkdir -p $D
for x in sep2023=2023-09-12T06:00 aug2021=2021-08-20T16:00 jun2024=2024-06-27T04:00 mar2010=2010-03-16T16:00; do (FLOOD_OUT=$D/${x%%=*} FLOOD_NOW=${x#*=}+00:00 python proto/flood_sources_log.py) & done
wait
time FLOOD_OUT=$D/now python proto/flood_sources_log.py
time FLOOD_OUT=$D/now python proto/flood_sources_log.py
cat $D/*/20*.jsonl | grep -E '"(nws|riverroad|mbta)"' | cut -c1-360
