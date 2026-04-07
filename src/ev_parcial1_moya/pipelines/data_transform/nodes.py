import pandas as pd

def integrar_logistica(envios: pd.DataFrame, rutas: pd.DataFrame, vehiculos: pd.DataFrame, incidencias: pd.DataFrame) -> pd.DataFrame:
    df_merged = envios.copy()
    
    # 1. Asegurar que las fechas sean tratadas como fechas antes de operar
    if 'fecha_entrega' in df_merged.columns:
        df_merged['fecha_entrega'] = pd.to_datetime(df_merged['fecha_entrega'], errors='coerce')
    if 'fecha_envio' in df_merged.columns:
        df_merged['fecha_envio'] = pd.to_datetime(df_merged['fecha_envio'], errors='coerce')

    # 2. Unir tablas
    if 'id_ruta' in df_merged.columns and 'id_ruta' in rutas.columns:
        df_merged = df_merged.merge(rutas, on='id_ruta', how='left')
        
    if 'id_vehiculo' in df_merged.columns and 'id_vehiculo' in vehiculos.columns:
        df_merged = df_merged.merge(vehiculos, on='id_vehiculo', how='left')
        
    if 'id_envio' in df_merged.columns and 'id_envio' in incidencias.columns:
        df_merged = df_merged.merge(incidencias, on='id_envio', how='left')
        
    # 3. Calcular días en tránsito (Ahora sí funcionará la resta)
    if 'fecha_entrega' in df_merged.columns and 'fecha_envio' in df_merged.columns:
        df_merged['dias_en_transito'] = (df_merged['fecha_entrega'] - df_merged['fecha_envio']).dt.days
        
    return df_merged