from kedro.pipeline import Pipeline, node, pipeline
from .nodes import integrar_logistica

def create_pipeline(**kwargs) -> Pipeline:
    return pipeline([
        node(
            func=integrar_logistica,
            inputs=["envios_cleaned", "rutas_cleaned", "vehiculos_cleaned", "incidencias_cleaned"],
            outputs="logistica_integrada",
            name="integrar_datos_logistica"
        )
    ])