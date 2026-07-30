import pandas as pd
import re


def add_virtual_column(df: pd.DataFrame, role: str, new_column: str) -> pd.DataFrame:
    groups = parse_role(role)
    if groups == None:
        return pd.DataFrame([])
    if not is_valid_column_name(new_column):
        return pd.DataFrame([])
    for column in df.columns:
        if not is_valid_column_name(column):
            return pd.DataFrame([])
    if groups[0] not in df.columns or groups[2] not in df.columns:
        return pd.DataFrame([])
    
    df[new_column] = df.eval(f"{groups[0]} {groups[1]} {groups[2]}")
    return df


def parse_role(role: str):
    pattern = r"\s*([A-Za-z_]+)\s*([+\-*])\s*([A-Za-z_]+)\s*"
    match = re.fullmatch(pattern, role)
    if match is None:
        return None

    return match.group(1), match.group(2), match.group(3)


def is_valid_column_name(name: str) -> bool:
    return re.fullmatch(r"[A-Za-z_]+", name) is not None


