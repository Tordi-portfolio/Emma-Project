# monitoring/simulate.py

import random
from monitoring.models import PipelineData

def generate_data():
    PipelineData.objects.create(
        pressure=random.uniform(30, 120),
        flow_rate=random.uniform(10, 100),
        temperature=random.uniform(20, 80)
    )