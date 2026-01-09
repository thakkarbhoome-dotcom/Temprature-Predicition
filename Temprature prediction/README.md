# Temperature Prediction Project

A machine learning project for temperature prediction using linear regression.

## Project Structure

- `train_model.py` - Trains the ML model and saves it
- `server.py` - API server for collecting temperature data
- `predict.py` - Predicts future temperatures using the trained model
- `data.csv` - Dataset containing temperature readings

## Requirements

- pandas
- scikit-learn
- joblib

## Installation

```bash
pip install -r requirements.txt
```

## Usage

### 1. Start the server
```bash
python server.py
```

### 2. Train the model
```bash
python train_model.py
```

### 3. Make predictions
```bash
python predict.py
```

## License

This project is open source and available under the MIT License.
