set -x
D=docs/proto/datacol/logger_test; rm -rf $D; mkdir -p $D
python proto/flood_sources_log.py selftest
FLOOD_OUT=$D/sep2023 FLOOD_NOW=2023-09-12T06:00+00:00 python proto/flood_sources_log.py
FLOOD_OUT=$D/sep2023 FLOOD_NOW=2023-09-12T06:30+00:00 python proto/flood_sources_log.py
FLOOD_OUT=$D/aug2021 FLOOD_NOW=2021-08-20T16:00+00:00 python proto/flood_sources_log.py
FLOOD_OUT=$D/mar2010 FLOOD_NOW=2010-03-16T16:00+00:00 python proto/flood_sources_log.py
FLOOD_OUT=$D/now python proto/flood_sources_log.py; cat $D/now/status.json; cut -c1-400 $D/now/*.jsonl; gzip -dc $D/*/raw/cocorahs/*.gz | grep -oE "\"L(at|ong)itude\": \"[^\"]*\"" | sort | uniq -c | sort -rn | head -5
