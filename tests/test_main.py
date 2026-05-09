import sys
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from main import load_and_process_data


def test_real_dataset_has_no_duplicates_after_processing(tmp_path):
    output_file = tmp_path / "processed_dataset.csv"

    df = load_and_process_data("data/dataset.csv", output_file)

    assert output_file.exists(), "Processed dataset file was not created"
    assert df.duplicated().sum() == 0, "Duplicate rows were not fully removed"

    saved_df = pd.read_csv(output_file)

    assert saved_df.duplicated().sum() == 0, "Saved processed file still contains duplicates"
    assert saved_df.shape == df.shape, "Saved file shape does not match returned DataFrame"


def test_duplicate_removal_logic_with_sample_file(tmp_path):
    input_file = tmp_path / "sample_dataset.csv"
    output_file = tmp_path / "sample_processed_dataset.csv"

    sample_df = pd.DataFrame({
        "id": [1, 1, 2, 2, 2],
        "value": ["A", "A", "B", "B", "C"]
    })

    sample_df.to_csv(input_file, index=False)

    result_df = load_and_process_data(input_file, output_file)

    assert len(result_df) == 3, "Duplicate removal did not return the expected number of rows"
    assert result_df.duplicated().sum() == 0, "Sample duplicate rows were not removed"
    assert output_file.exists(), "Sample processed file was not created"
