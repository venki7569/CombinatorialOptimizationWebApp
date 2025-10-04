import time
from functools import wraps
from typing import Callable, Any

class Timer:
    """Simple timer utility for measuring execution time"""
    
    def __init__(self):
        self.start_time = None
        self.end_time = None
    
    def start(self):
        """Start the timer"""
        self.start_time = time.time()
        return self
    
    def stop(self):
        """Stop the timer and return elapsed time"""
        self.end_time = time.time()
        return self.elapsed_time()
    
    def elapsed_time(self):
        """Get elapsed time in seconds"""
        if self.start_time is None:
            return 0
        end = self.end_time if self.end_time else time.time()
        return end - self.start_time

def time_function(func: Callable) -> Callable:
    """Decorator to time function execution"""
    @wraps(func)
    def wrapper(*args, **kwargs) -> tuple[Any, float]:
        timer = Timer()
        timer.start()
        result = func(*args, **kwargs)
        execution_time = timer.stop()
        return result, execution_time
    return wrapper

def measure_time(func: Callable) -> Callable:
    """Alternative decorator that returns result with timing info"""
    @wraps(func)
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        end = time.time()
        return {
            'result': result,
            'execution_time': end - start
        }
    return wrapper
