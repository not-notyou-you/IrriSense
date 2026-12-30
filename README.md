# IrriSense
A Streamlit dashboard that predicts whether an irrigation pump should be **ON or OFF** with a Random Forest, then turns the prediction into advice:

- **ON:** estimated seconds left until the pump stops
- **OFF:** the soil moisture level at which to start watering
- **Warning:** "check manually" when the model's advice looks odd (wet soil but ON, or never watering however dry the soil gets)

This project started as a soil nitrogen predictor. The old model relied on a feature computed from the target, so the target was changed. `Irrigation_Model.ipynb` documents why.

## Structure

| Path | Description |
| --- | --- |
| `app.py` | Streamlit dashboard (entry point) |
| `predictor.py` | Loads the model, exposes `advise()` |
| `Irrigation_Model.ipynb` | EDA, preprocessing, tuning, training, and evaluation |
| `model_irrigation.pkl` | Trained model, written by the notebook |
| `data/TARP.csv` | Raw dataset ([Kaggle](https://www.kaggle.com/datasets/nelakurthisudheer/dataset-for-predicting-watering-the-plants)) |
| `data/cleaned_TARP.csv` | Output of the old preprocessing (not used by the code) |
| `assets/` | Dashboard styles, SVG favicon, and background image |
| `.streamlit/config.toml` | Dashboard theme |
| `arsip/` | Archive: old notebooks, code, and nitrogen model |

## Usage

```bash
pip install -r requirements.txt
streamlit run app.py
```

To retrain, run all cells in `Irrigation_Model.ipynb` from the repository root (also needs `matplotlib`, `seaborn`, and Jupyter).

## Limitations

- `Status` in the dataset appears to be generated from fixed rules, so the 99.98% test accuracy does not show how the model performs in a real field.
- The dataset does not document the unit of `Time` (0-110). Seconds is an assumption.
- Not tested with real sensor data. Do not use it as the only basis for irrigation.
