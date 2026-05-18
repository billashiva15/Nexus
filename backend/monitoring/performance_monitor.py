import time
from functools import wraps
from typing import Callable

from backend.monitoring.logs import LoggerService


class PerformanceMonitor:
    """
    Measures execution time for services and workflows.
    """

    def __init__(self):
        self.logger = LoggerService()

    def track(
        self,
        operation_name: str,
    ):
        def decorator(function: Callable):
            @wraps(function)
            def wrapper(*args, **kwargs):
                start_time = time.time()

                result = function(*args, **kwargs)

                end_time = time.time()
                duration = round(end_time - start_time, 4)

                self.logger.info(
                    f"[Performance] {operation_name} completed in {duration}s"
                )

                return result

            return wrapper

        return decorator