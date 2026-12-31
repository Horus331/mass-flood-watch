set -x
D=docs/proto/datacol/logger_test; rm -rf $D/now $D/mar2010; mkdir -p $D
(FLOOD_OUT=$D/mar2010 FLOOD_NOW=2010-03-16T16:00+00:00 python proto/flood_sources_log.py; FLOOD_OUT=$D/mar2010 FLOOD_NOW=2010-03-20T16:00+00:00 python proto/flood_sources_log.py) &
(FLOOD_OUT=$D/now python proto/flood_sources_log.py; FLOOD_OUT=$D/now python proto/flood_sources_log.py) &
wait
grep riverroad $D/*/20*.jsonl | cut -c1-330
