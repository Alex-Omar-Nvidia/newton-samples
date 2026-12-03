# Contributing to Newton Samples

This project accepts contributions from NVIDIANs only.

## Contributor Expectations

1. Examples must come with tests to verify their correctness automatically.
2. Examples must run and pass their tests against both the **locked dependencies** and **Newton `main`**.
3. Examples must be continually updated to resolve any detected vulnerabilities.

PR CI checks examples against the locked dependencies installed by `uv sync --locked`
in the [CPU](.github/workflows/quality.yml) and [GPU](.github/workflows/tests.yml)
workflows. The [nightly workflow](.github/workflows/newton-main.yml) also checks
examples against the latest Newton `main` every night. An example is flagged as
broken if it fails to run or pass its tests against `main`, and an issue is
assigned to its maintainers as described below.


## Sample Layout

Each sample lives in its own folder, which holds everything that belongs to it:

```
examples/<category>/<sample>/
  __init__.py
  example_<sample>.py   # run with: uv run -m examples <sample>
  README.md             # usage, configuration, and validation
  images/               # screenshots referenced by README.md
  tests/
    __init__.py
    test_<sample>.py
```

Add a card for the sample to the table in the top-level [README](README.md#examples).


## Registering as a Contributor

To register as a contributor, please add your sample's folder to [`.github/CODEOWNERS`](.github/CODEOWNERS) with your GitHub handle, for example `/examples/<category>/<sample>/ @your-handle`. This is how you identify yourself as a maintainer for your example. When the nightly run against Newton `main` fails, the issue is assigned to the owners of the failing sample.


## Remediation Process

1. When your contribution falls out of compliance we will open a Github issue and assign it to you.
2. After 7, 14, and 21 days of no remediation we will ping the issue.
3. After 28 days of no remediation the contribution will be removed from Newton Samples. You may request an extension in the Github issue.
