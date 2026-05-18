from datetime import datetime
from typing import Any, Dict, List


class MetricsCollector:
    """
    Stores runtime business and AI metrics.
    """

    def __init__(self):
        self.metrics: List[Dict[str, Any]] = []

    def record_metric(
        self,
        metric_name: str,
        metric_value: Any,
        category: str = "general",
    ) -> Dict[str, Any]:
        metric = {
            "metric_name": metric_name,
            "metric_value": metric_value,
            "category": category,
            "timestamp": datetime.utcnow().isoformat(),
        }

        self.metrics.append(metric)

        return metric

    def get_metrics(
        self,
        category: str | None = None,
    ) -> List[Dict[str, Any]]:
        if category:
            return [
                metric
                for metric in self.metrics
                if metric["category"] == category
            ]

        return self.metrics

    def summary(self) -> Dict[str, Any]:
        return {
            "total_metrics": len(self.metrics),
            "categories": list(
                set(metric["category"] for metric in self.metrics)
            ),
        }