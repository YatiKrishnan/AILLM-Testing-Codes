from deepeval.metrics import GEval
from framework.metrics_config import METRICS_CONFIG
from framework.config import THRESHOLDS


#----------------------------------
# Create a Generic Metric Builder
#----------------------------------

def build_metric(name, criteria, params, threshold):
    return GEval(
        name=name,
        criteria=criteria,
        evaluation_params=params,
        threshold=threshold
    )
    
def get_metric(metric_name):
    config = METRICS_CONFIG[metric_name]
    
    return build_metric(
        name=metric_name,
        criteria=config["criteria"],
        params=config["params"],
        threshold=THRESHOLDS.get(metric_name, 0.7)
    )
    
    