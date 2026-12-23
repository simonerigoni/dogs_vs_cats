# Dogs vs Cats with Google AutoML

[![CI](https://github.com/simonerigoni/dogs_vs_cats/actions/workflows/ci.yml/badge.svg?branch=master)](https://github.com/simonerigoni/dogs_vs_cats/actions/workflows/ci.yml?query=branch%3Amaster) [![License](https://img.shields.io/github/license/simonerigoni/dogs_vs_cats)](LICENSE.md) [![Python](https://img.shields.io/badge/python-3.15-blue)](pyproject.toml) [![uv](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/astral-sh/uv/main/assets/badge/v0.json)](https://github.com/astral-sh/uv) [![pre-commit](https://img.shields.io/badge/pre--commit-enabled-brightgreen?logo=pre-commit)](https://github.com/pre-commit/pre-commit) [![Renovate](https://img.shields.io/badge/renovate-enabled-brightgreen?logo=renovatebot)](https://renovatebot.com)

## Introduction

The goal of the project is to use [Google AutoML](https://cloud.google.com/automl) to classify whether images contain either a dog or a cat.

## Software and Libraries

This project uses Python 3.15 and the most important packages are:

- [Google Cloud](https://pypi.org/project/google-cloud/)
- [dash](https://plot.ly/dash/)

## Data

Have a look at the `data` folder and its [DATA.md](data/DATA.md) file.

## Local configuration

To set up a local environment and install all dependencies, run `uv sync` from the project folder.

Copy [`.env.example`](.env.example) to `.env` and fill in the placeholders with your Google Cloud values. The application reads `ENV`, `BUCKET_NAME`, `CREDENTIALS_JSON_FILE_PATH`, `PROJECT_ID`, and `MODEL_ID` from that file (or from `local.settings.json`). Do not commit `.env` or the credentials JSON file.

Then run the checks with:

```bash
uv run pre-commit run --all-files
uv run pytest
```

## Code Quality

Code quality is maintained through automated checks and linting using pre-commit.

Pre-commit is a framework for managing and maintaining multi-language pre-commit hooks. A pre-commit hook is a script that runs before a commit operation in a version control system. This allows to shift left code quality checks and remediations. You can change the hooks by updating the file `.pre-commit-config.yaml`.

To trigger the pre-commit hooks without an actual commit you can run `pre-commit run --all-files -v`.

It is also possible to run manually the individual tools:

- `uv run ruff check --fix`
- `uv run ruff format .`
- `uv run pyright .`

## Testing

Tests are implemented using `pytest` and coverage is tracked with `pytest-cov`. See [tests/TESTS.md](tests/TESTS.md) for how to run them and what each test file covers; the coverage report is in [tests/COVERAGE.md](tests/COVERAGE.md).

## Running the code

The code for generating the `all_data.csv` to map the images to let Google AutoML Vision generate a model is provided in the [Jupyter Notebook](http://ipython.org/notebook.html) _dogs_vs_cats.ipynb_

If you download it simply run the command `jupyter notebook dogs_vs_cats.ipynb` in the folder were the file is located

From the project folder run `python dash_app.py` to start the dash application. The default url to connect to it is http://127.0.0.1:8050/

To classify an image from the command line, run `python -m src.predict` or `python -m src.predict --image_path path/to/image.jpg`.

## Results

The dash application 

![Home](images/home.JPG)

When no image is give in input the application gives an overview of the dataset in the home page

When an image is submitted with the **Classify Message** button the resulting category is shown

![Classification Result](images/classification_result.JPG)

## List of activities

In the [TODO.md](TODO.md) file you can find the list of tasks and ongoing activities.

## Licensing and Acknowledgements

Have a look at [LICENSE.md](LICENSE.md) and many thanks to [Kaggle](https://www.kaggle.com/) for the dataset.

## Outro

I hope this repository was interesting and thank you for taking the time to check it out. On my website you can find an [article](https://www.simonerigoni.net/) about it, on Medium a [story](https://medium.com/@simone-rigoni01/classify-dogs-and-cats-with-google-automl-2ae6eac64117) and on my Blogspot you can find the same [post](https://simonerigoni01.blogspot.com/) in Italian. Let me know if you have any question and if you like the content that I create feel free to [buy me a coffee](https://www.buymeacoffee.com/simonerigoni).
