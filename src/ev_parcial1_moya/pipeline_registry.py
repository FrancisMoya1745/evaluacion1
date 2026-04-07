from typing import Dict
from kedro.pipeline import Pipeline
from .pipelines import data_cleaning, data_transform, data_validation

def register_pipelines() -> Dict[str, Pipeline]:
    cleaning_pipeline = data_cleaning.create_pipeline()
    transform_pipeline = data_transform.create_pipeline()
    validation_pipeline = data_validation.create_pipeline()

    return {
        "cleaning": cleaning_pipeline,
        "transform": transform_pipeline,
        "validation": validation_pipeline,
        "__default__": cleaning_pipeline + transform_pipeline + validation_pipeline
    }