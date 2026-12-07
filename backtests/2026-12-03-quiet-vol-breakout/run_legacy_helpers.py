import math, numpy as np, datetime as dt
def jclean(o):
    if isinstance(o, dict): return {str(k): jclean(v) for k, v in o.items()}
    if isinstance(o, (list, tuple)): return [jclean(x) for x in o]
    if isinstance(o, (np.floating, float)): return None if (math.isnan(o) or math.isinf(o)) else float(o)
    if isinstance(o, (np.integer,)): return int(o)
    if isinstance(o, (np.bool_,)): return bool(o)
    if isinstance(o, (dt.datetime, dt.date)): return o.isoformat()
    return o
