"""Unit tests of the config module."""

import runpy

import pytest

from src import config


def test_config_defaults():
    assert config.PROJECT_NAME == "dogs_vs_cats"
    assert config.DATA_FOLDER == "data/"
    assert config.KAGGLE_FOLDER.endswith("kaggle/train/")
    assert config.GCP_FOLDER.endswith("gcp/")
    assert config.CSV_FILENAME == "all_data.csv"
    assert config.LABELS == ["cat", "dog"]
    assert config.DEFAULT_TEST_IMAGE.endswith("test/1.jpg")


# Printed by `python -m src.config`, in definition order.
CONSTANTS = [
    "PROJECT_NAME",
    "DATA_FOLDER",
    "KAGGLE_FOLDER",
    "GCP_FOLDER",
    "CSV_FILENAME",
    "LABELS",
    "DEFAULT_TEST_IMAGE",
    "ENV",
    "BUCKET_NAME",
]


def test_python_dash_m_prints_constants(capsys: pytest.CaptureFixture[str]) -> None:
    """python -m src.config prints each constant's name and value."""
    namespace = runpy.run_module("src.config", run_name="__main__")
    lines = capsys.readouterr().out.splitlines()
    expected = ["Config"] + [f"{name} = {namespace[name]!r}" for name in CONSTANTS]
    assert lines == expected
