import pandas as pd

def generar_reporte_validacion(df: pd.DataFrame) -> dict:
    """Genera un reporte con métricas finales."""
    return {
        "total_filas_finales": int(len(df)),
        "total_columnas": int(len(df.columns)),
        "valores_nulos_restantes": df.isnull().sum().to_dict()
    }