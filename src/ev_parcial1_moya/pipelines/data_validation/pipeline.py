from kedro.pipeline import Pipeline, node, pipeline
from .nodes import generar_reporte_validacion

def create_pipeline(**kwargs) -> Pipeline:
    return pipeline([
        node(
            func=generar_reporte_validacion,
            inputs="logistica_integrada",
            outputs="reporte_validacion",
            name="validar_integridad"
        )
    ])