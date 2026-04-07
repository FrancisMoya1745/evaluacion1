import pandas as pd
import numpy as np

def limpiar_datos(df: pd.DataFrame, columnas_fecha: list, columnas_string: list, estrategia: str) -> pd.DataFrame:
    # 1. Eliminar caracteres que rompen el encoding en todo el DataFrame
    df = df.applymap(lambda x: x.encode('ascii', 'ignore').decode('ascii') if isinstance(x, str) else x)

    # 2. Eliminar duplicados
    df = df.drop_duplicates()
    
    # 3. Estandarizar fechas
    for col in columnas_fecha:
        if col in df.columns:
            df[col] = pd.to_datetime(df[col], dayfirst=True, errors='coerce')
            
    # 4. Normalizar strings
    for col in columnas_string:
        if col in df.columns:
            df[col] = df[col].astype(str).str.strip().str.title()
            
    # 5. Tratar nulos
    num_cols = df.select_dtypes(include=[np.number]).columns
    cat_cols = df.select_dtypes(include=['object']).columns
    
    if estrategia == "median" and len(num_cols) > 0:
        df[num_cols] = df[num_cols].fillna(df[num_cols].median())
    if len(cat_cols) > 0:
        df[cat_cols] = df[cat_cols].fillna(df[cat_cols].mode().iloc[0])
        
    return df