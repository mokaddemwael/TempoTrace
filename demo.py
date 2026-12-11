from datetime import date, timedelta
from random import Random
from time import perf_counter
from temporal import Event, repeated_dispensing, infer_followup
rng=Random(42)
base=date(2027,1,1)
for n in (1000,10000,100000):
    events=[Event(f'P{rng.randrange(n//10)}',f'M{rng.randrange(3)}',base+timedelta(days=rng.randrange(365))) for _ in range(n)]
    start=perf_counter(); results=repeated_dispensing(events); elapsed=perf_counter()-start
    print(f'{n:>6} synthetic events: {len(results):>5} matches, {elapsed:.4f} s')
print(infer_followup([Event('P-demo','M-demo',base+timedelta(days=x)) for x in [0,30,60,90]]))
