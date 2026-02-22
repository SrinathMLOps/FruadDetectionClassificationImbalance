"""
Feast Feature Definitions for Fraud Detection
"""

from datetime import timedelta
from feast import Entity, Feature, FeatureView, FileSource, ValueType

# Define transaction entity
transaction = Entity(
    name="transaction_id",
    value_type=ValueType.STRING,
    description="Transaction identifier"
)

# Define feature source
transaction_source = FileSource(
    path="../../data/processed/train.csv",
    timestamp_field="Time"
)

# Define feature view
transaction_features = FeatureView(
    name="transaction_features",
    entities=["transaction_id"],
    ttl=timedelta(days=1),
    features=[
        Feature(name="Amount_scaled", dtype=ValueType.FLOAT),
        Feature(name="Hour", dtype=ValueType.FLOAT),
        Feature(name="Day", dtype=ValueType.INT64),
        Feature(name="V1", dtype=ValueType.FLOAT),
        Feature(name="V2", dtype=ValueType.FLOAT),
        Feature(name="V3", dtype=ValueType.FLOAT),
        # Add V4-V28 as needed
    ],
    online=True,
    source=transaction_source,
    tags={"team": "fraud_detection"}
)
