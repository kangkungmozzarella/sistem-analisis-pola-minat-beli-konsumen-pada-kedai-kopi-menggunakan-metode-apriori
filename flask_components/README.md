
# Market Basket Analysis - Flask Application

## Quick Start

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Run the application:
```bash
python app.py
```

3. Open browser: http://localhost:5000

## API Endpoints

- `/api/data` - Get all analysis data
- `/api/predict` - POST basket for recommendations

## File Structure

- `flask_data_package.json` - Main data
- `models/` - Trained models
- `data/` - Processed datasets  
- `results/` - Analysis results
- `visualizations/` - Chart data

## Usage

```python
# Load prediction system
import pickle
with open('models/prediction_functions.pkl', 'rb') as f:
    predict_products = pickle.load(f)['predict_products']

# Get recommendations
recommendations = predict_products(['Americano'])
```
