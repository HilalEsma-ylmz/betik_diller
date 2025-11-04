from functools import wraps
import time

def timer(func):
    @wraps(func)
    def wrapper(*args,**kwargs):
        t0= time.perf_counter() # 0.andaki time
        result=func(*args,**kwargs)
        total_time=time.perf_counter()-t0
        print("total_time: ", total_time)
        return result
    return wrapper


def required_columns(requireds: set[str]):
    """Decorator to ensure rows contain the required columns before processing."""
    def deco(func):
        @wraps(func)
        def wrapper(rows, *args, **kwargs):
            if not rows:
                raise ValueError("Boş veri seti")
            first_row = rows[0]
            if not isinstance(first_row, dict):
                raise TypeError("Satırlar sözlük olmalı (DictReader bekleniyor)")
            keys = set(first_row.keys())
            missing = requireds - keys
            if missing:
                raise ValueError(f"Eksik kolon(lar): {', '.join(sorted(missing))}")
            return func(rows, *args, **kwargs)
        return wrapper
    return deco
        
                


