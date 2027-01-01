import sys; sys.path.insert(0, 'proto'); import flood_sources_log as f, datetime as dt, inspect
f.NOW = dt.datetime(2026, 12, 23, tzinfo=f.UTC); s = inspect.getsource(f.worcester) + inspect.getsource(f.call_rows)
exec(s.replace('dt.datetime(2027, 1, 1, tzinfo=UTC)', 'dt.datetime(2026, 1, 1, tzinfo=UTC)').replace("'2027-01-01'", "'2026-01-01'"), f.__dict__)
R, raw = f.worcester(None); print(len(R)); k = [r for r in R if r['t'] < '2026-12-20']; print(len(k), k[:2])
