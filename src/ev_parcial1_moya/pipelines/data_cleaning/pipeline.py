from kedro.pipeline import Pipeline, node, pipeline
from .nodes import limpiar_datos

def create_pipeline(**kwargs) -> Pipeline:
    return pipeline([
        node(func=limpiar_datos, inputs=["envios_raw", "params:columnas_fecha", "params:columnas_string", "params:estrategia_nulos"], outputs="envios_cleaned", name="limpiar_envios"),
        node(func=limpiar_datos, inputs=["rutas_raw", "params:columnas_fecha", "params:columnas_string", "params:estrategia_nulos"], outputs="rutas_cleaned", name="limpiar_rutas"),
        node(func=limpiar_datos, inputs=["vehiculos_raw", "params:columnas_fecha", "params:columnas_string", "params:estrategia_nulos"], outputs="vehiculos_cleaned", name="limpiar_vehiculos"),
        node(func=limpiar_datos, inputs=["incidencias_raw", "params:columnas_fecha", "params:columnas_string", "params:estrategia_nulos"], outputs="incidencias_cleaned", name="limpiar_incidencias"),
    ])