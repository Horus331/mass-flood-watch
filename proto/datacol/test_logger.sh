set -x
D=docs/proto/datacol/logger_test; rm -rf $D; mkdir -p $D
python proto/flood_sources_log.py selftest
FLOOD_OUT=$D/sep2023 FLOOD_NOW=2023-09-12T06:00+00:00 python proto/flood_sources_log.py
FLOOD_OUT=$D/sep2023 FLOOD_NOW=2023-09-12T06:30+00:00 python proto/flood_sources_log.py
FLOOD_OUT=$D/aug2021 FLOOD_NOW=2021-08-20T16:00+00:00 python proto/flood_sources_log.py
FLOOD_OUT=$D/mar2010 FLOOD_NOW=2010-03-16T16:00+00:00 python proto/flood_sources_log.py
cat $D/sep2023/2023-09.jsonl | cut -c1-600 | head -30; cat $D/aug2021/2021-08.jsonl | cut -c1-500 | head -25; cut -c1-300 $D/mar2010/2010-03.jsonl | head -20; ls -laR $D
