# Sleep Apnea Data Analysis

This project analyzes sleep apnea patient data including respiratory flow, SPO2 levels, thoracic movement, and sleep profiles.

## Project Structure

```
internship/
├── Data/                    # Raw patient data (AP01-AP05)
│   ├── AP01/
│   ├── AP02/
│   ├── AP03/
│   ├── AP04/
│   └── AP05/
├── Dataset/                 # Processed datasets
│   └── breathing_dataset.csv
├── scripts/                 # Python scripts & Jupyter notebooks
│   ├── create_dataset.py
│   └── *.ipynb
├── Visualizations/          # Output visualizations
├── requirements.txt         # Project dependencies
└── README.md
```

## Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd internship
```

2. Create and activate a virtual environment:
```bash
python -m venv venv
.\venv\Scripts\Activate.ps1  # Windows
# source venv/bin/activate    # Linux/Mac
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

## Requirements

- Python 3.12
- TensorFlow 2.19.0
- NumPy 2.0.2
- SciPy 1.16.3
- Pandas 2.2.2
- Matplotlib 3.10.0
- Scikit-learn 1.6.1

## Usage

### Create Dataset
```bash
python scripts/create_dataset.py
```

This script processes raw patient data from the `Data/` folder and generates a consolidated dataset in `Dataset/breathing_dataset.csv`.

## Data Description

The project includes data from 5 patients (AP01-AP05) with the following measurements:
- **Flow**: Respiratory flow measurements
- **Flow Events**: Detected respiratory events
- **Sleep Profile**: Sleep stage information
- **SPO2**: Blood oxygen saturation levels
- **Thorac**: Thoracic movement data

## License

[Add your license here]

## Contributors

[Add contributors here]
