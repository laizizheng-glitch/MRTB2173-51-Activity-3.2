# CI/CD Duplicate Removal Project

This project demonstrates an Agile Data Science workflow for automating duplicate row removal from a dataset.

## Purpose

The project uses Python, pandas, pytest, GitHub, and GitHub Actions to:

1. Load a CSV dataset.
2. Remove duplicate rows.
3. Save the cleaned dataset.
4. Test the duplicate removal logic automatically.
5. Trigger automated validation through GitHub Actions.

## Project Structure

```text
MRTB2173-51-Activity-3.2/
├── .github/
│   └── workflows/
│       └── ci_cd_pipeline.yml
├── data/
│   ├── dataset.csv
│   └── processed_dataset.csv
├── src/
│   └── main.py
├── tests/
│   └── test_main.py
├── .gitignore
├── README.md
└── requirements.txt
```

## Agile Data Science

In Agile Data Science, data preparation is treated as an iterative, testable, and automated workflow rather than a one-time manual task.
