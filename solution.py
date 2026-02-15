import pandas
import re

def add_virtual_column(df: pandas.DataFrame, role: str, new_column: str) -> pandas.DataFrame:
    if any(a is None for a in (df, role, new_column)):
        return pandas.DataFrame([])

    pattern = r'^\s*([A-Za-z_]+)\s*([-+*])\s*([A-Za-z_]+)\s*$'
    match = re.fullmatch(pattern, role)
    if not match:
        return pandas.DataFrame([])

    if not(re.match(r'^[A-Za-z_]+$', new_column)):
        return pandas.DataFrame([])

    if new_column in df.columns:
        return pandas.DataFrame([])

    column_one, operator, column_two = match.groups()

    if not all(col in df.columns for col in [column_one, column_two]):
        return pandas.DataFrame([])

    virtual_df = df.copy()

    match operator:
        case '+':
            virtual_df[new_column] = virtual_df[column_one] + virtual_df[column_two]
        case '-':
            virtual_df[new_column] = virtual_df[column_one] - virtual_df[column_two]
        case '*':
            virtual_df[new_column] = virtual_df[column_one] * virtual_df[column_two]
        case _:
            return pandas.DataFrame([])

    return virtual_df



