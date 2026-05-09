from pathlib import Path
import pandas as pd


def load_and_process_data(filepath="data/dataset.csv", output_path="data/processed_dataset.csv"):
    """
    Loads a CSV dataset, removes duplicate rows, saves the processed dataset,
    and returns the cleaned DataFrame.
    """
    input_file = Path(filepath)
    output_file = Path(output_path)

    if not input_file.exists():
        raise FileNotFoundError(f"Input file not found: {input_file}")

    output_file.parent.mkdir(parents=True, exist_ok=True)

    df = pd.read_csv(input_file)
    original_shape = df.shape

    processed_df = df.drop_duplicates().reset_index(drop=True)
    processed_df.to_csv(output_file, index=False)

    print(f"Original dataset shape: {original_shape}")
    print(f"Processed dataset shape: {processed_df.shape}")
    print(f"Duplicates removed: {len(df) - len(processed_df)}")
    print(f"Processed dataset saved to {output_file}")

    return processed_df


if __name__ == "__main__":
    load_and_process_data()
# CI/CD validation trigger update: 2026-05-09T13:30:58.014836+00:00
