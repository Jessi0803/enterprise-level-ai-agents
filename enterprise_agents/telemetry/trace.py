
from time import time
from typing import Callable

def traced(fn: Callable):
    def wrapper(*args, **kwargs):
        t0 = time()
        out = fn(*args, **kwargs)
        dt = time() - t0
        return {"elapsed_s": round(dt, 4), "result": out}
    return wrapper
