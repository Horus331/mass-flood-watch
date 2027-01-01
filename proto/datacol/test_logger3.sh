set -x
python proto/flood_sources_log.py selftest
D=docs/proto/datacol/logger_test; rm -rf $D; mkdir -p $D
FLOOD_OUT=$D/sep2023 FLOOD_NOW=2023-09-12T06:00+00:00 python proto/flood_sources_log.py
time FLOOD_OUT=$D/now python proto/flood_sources_log.py
time FLOOD_OUT=$D/now python proto/flood_sources_log.py
cat $D/*/status.json; cat $D/*/20*.jsonl | grep -E '"(worcester|riverroad)"' | cut -c1-360
