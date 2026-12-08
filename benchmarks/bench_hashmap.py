import time
from algorithms.hashmap import HashMap

N = 100_000
keys = list(range(N))

def bench(make, put, get):
    m = make()
    t0 = time.perf_counter()
    for k in keys: put(m, k, k)
    t1 = time.perf_counter()
    for k in keys: get(m, k)
    t2 = time.perf_counter()
    return t1 - t0, t2 - t1

# your turn: call bench() for HashMap and for dict, then print
# insert and lookup times and the ratio (yours / dict)
hm_ins, hm_get = bench(HashMap, lambda m,k,v: m.put(k,v), lambda m,k: m.get(k))
d_ins,  d_get  = bench(dict,    lambda m,k,v: m.__setitem__(k,v), lambda m,k: m[k])

print(f"insert: HashMap {hm_ins:.3f}s  dict {d_ins:.3f}s  ratio {hm_ins/d_ins:.1f}x")
print(f"lookup: HashMap {hm_get:.3f}s  dict {d_get:.3f}s  ratio {hm_get/d_get:.1f}x")

