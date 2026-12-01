# Contributing to Newton Samples

Contributions are currently limited to Nvidians only.

## Contributor Expectations

1. Examples must come with tests to verify their correctness automatically.
2. Examples must run against the **latest minor version** of Newton.
3. Examples must be continually updated to resolve any detected vulnerabilities.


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
