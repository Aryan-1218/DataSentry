import numpy as np
import pandas as pd

def load_dataset(file_path):
    """Load A CSV Dataset."""

    try:
        df = pd.read_csv(file_path)
        return df

    except Exception as error:
        print("Error To Load Dataset:", error)
        return None

def inspect_dataset(df):
    """Inspect The Basic Structre Of Dataset."""

    if df is None:
        print("No Dataset Available.")
        return

    print("\n====================== Dataset Inspection =================================")

    rows, coloumn = df.shape

    print("\nTotal Rows: ", rows)
    print("Total Column: ", coloumn)

    print("\nColumn Names: ")
    print(list(df.columns))

    print("Datatype: ")
    print(df.dtypes)

    print("\nMissing Values:")
    print(df.isnull().sum())

    print("\nDuplicate Records:", df.duplicated().sum())


if __name__ == "__main__":

    file_path = "data/sample/students.csv"

    dataset = load_dataset(file_path)

    inspect_dataset(dataset)
