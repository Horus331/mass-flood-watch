import os
os.environ.setdefault("NUMBA_NUM_THREADS", "1")   # the test cases are tiny: many threads only get in each other's way
