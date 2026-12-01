# AirQuality Log

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB) ![Dependencies](https://img.shields.io/badge/dependencies-none-16A34A) ![License](https://img.shields.io/badge/license-MIT-blue)

<p align="center"><img src="assets/banner.svg" alt="AirQuality Log animated banner" width="100%"></p>

AirQuality Log turns local particulate-sensor readings into daily summaries. It keeps the raw observations on the machine and does not translate measurements into health advice.

## Features
- Reads timestamped PM2.5 and PM10 CSV observations.
- Reports daily mean, maximum and sample count for each metric.
- Rejects negative or non-finite readings with line numbers.
- Exports JSON for plotting or downstream analysis.

## Quick start
Python 3.10+; Python standard library only.

```bash
python3 main.py sensor.csv
python3 main.py sensor.csv --json
python3 main.py --self-test
python3 -m unittest discover -s tests -v
```

## Input and output
CSV columns: timestamp,pm25,pm10. Concentrations are treated as supplied; units should be consistent across the file.

## Scope
This is a data-quality and descriptive-statistics tool. It does not calculate official air-quality indices or provide medical guidance.

## Layout
- `main.py` - command-line application.
- `tests/test_main.py` - synthetic regression tests.
- `assets/banner.svg` - lightweight animated project graphic.
- `.github/workflows/tests.yml` - automated test workflow.

## Contributing
Include a small synthetic fixture and an expected result with bug reports. Keep processing local and add regression tests for new behavior.

## License
MIT. See [LICENSE](LICENSE).

More projects and notes: [error404dt.ir](https://error404dt.ir).
