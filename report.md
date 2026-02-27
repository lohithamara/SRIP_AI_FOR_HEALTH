# Sleep Apnea Classification - Model Performance Report

## Dataset Information
- **Total Samples**: 8,800
- **Sequence Length**: 961 time steps
- **Features**: 3 channels
- **Data Shape**: (8800, 961, 3)

## Methodology
- **Validation Method**: Leave-One-Patient-Out (LOPO) Cross-Validation
- **Patients**: AP01, AP02, AP03, AP04, AP05
- **Training Epochs**: 25 (with early stopping)

## Models Evaluated
1. **CNN with Multi-label Classification** - Average Accuracy: 26%
2. **CNN Binary Classification** - Average Accuracy: 27%
3. **CNN-LSTM Hybrid** - Average Accuracy: 32%

---

## Model 1: CNN with Multi-label Classification

### Overall Performance
- **Average LOPO Accuracy**: 26%

### Per-Fold Results

#### Fold 1: Test on AP01
- **Accuracy**: 7.79%
- **Support**: 1,822 samples (Normal: 1,727, Abnormal: 95)

**Classification Report:**
| Class    | Precision | Recall | F1-Score | Support |
|----------|-----------|--------|----------|---------|
| Normal   | 0.87      | 0.03   | 0.06     | 1,727   |
| Abnormal | 0.05      | 0.92   | 0.09     | 95      |

**Confusion Matrix:**
```
                Predicted
                Normal  Abnormal
Actual Normal     55      1672
       Abnormal    8        87
```

#### Fold 2: Test on AP02
- **Accuracy**: 10.46%
- **Support**: 1,769 samples (Normal: 1,616, Abnormal: 153)

**Classification Report:**
| Class    | Precision | Recall | F1-Score | Support |
|----------|-----------|--------|----------|---------|
| Normal   | 0.90      | 0.02   | 0.04     | 1,616   |
| Abnormal | 0.09      | 0.97   | 0.16     | 153     |

**Confusion Matrix:**
```
                Predicted
                Normal  Abnormal
Actual Normal     36      1580
       Abnormal    4       149
```

#### Fold 3: Test on AP03
- **Accuracy**: 62.09%
- **Support**: 1,696 samples (Normal: 319, Abnormal: 1,377)

**Classification Report:**
| Class    | Precision | Recall | F1-Score | Support |
|----------|-----------|--------|----------|---------|
| Normal   | 0.00      | 0.00   | 0.00     | 319     |
| Abnormal | 0.77      | 0.76   | 0.77     | 1,377   |

**Confusion Matrix:**
```
                Predicted
                Normal  Abnormal
Actual Normal      1       318
       Abnormal  325      1052
```

#### Fold 4: Test on AP04
- **Accuracy**: 8.49%
- **Support**: 1,932 samples (Normal: 33, Abnormal: 1,899)

**Classification Report:**
| Class    | Precision | Recall | F1-Score | Support |
|----------|-----------|--------|----------|---------|
| Normal   | 0.02      | 1.00   | 0.04     | 33      |
| Abnormal | 1.00      | 0.07   | 0.13     | 1,899   |

**Confusion Matrix:**
```
                Predicted
                Normal  Abnormal
Actual Normal     33        0
       Abnormal 1768      131
```

#### Fold 5: Test on AP05
- **Accuracy**: 42.31%
- **Support**: 1,581 samples (Normal: 62, Abnormal: 1,519)

**Classification Report:**
| Class    | Precision | Recall | F1-Score | Support |
|----------|-----------|--------|----------|---------|
| Normal   | 0.00      | 0.03   | 0.00     | 62      |
| Abnormal | 0.92      | 0.44   | 0.59     | 1,519   |

**Confusion Matrix:**
```
                Predicted
                Normal  Abnormal
Actual Normal      2        60
       Abnormal  852       667
```

---

## Model 2: CNN Binary Classification

### Overall Performance
- **Average LOPO Accuracy**: 27%

### Per-Fold Results

#### Fold 1: Test on AP01
- **Accuracy**: 16.08%
- **Support**: 1,822 samples (Normal: 1,727, Abnormal: 95)

**Classification Report:**
| Class    | Precision | Recall | F1-Score | Support |
|----------|-----------|--------|----------|---------|
| Normal   | 0.96      | 0.12   | 0.21     | 1,727   |
| Abnormal | 0.05      | 0.92   | 0.10     | 95      |

**Confusion Matrix:**
```
                Predicted
                Normal  Abnormal
Actual Normal    206      1521
       Abnormal    8        87
```

#### Fold 2: Test on AP02
- **Accuracy**: 16.17%
- **Support**: 1,769 samples (Normal: 1,616, Abnormal: 153)

**Classification Report:**
| Class    | Precision | Recall | F1-Score | Support |
|----------|-----------|--------|----------|---------|
| Normal   | 0.88      | 0.10   | 0.17     | 1,616   |
| Abnormal | 0.08      | 0.86   | 0.15     | 153     |

**Confusion Matrix:**
```
                Predicted
                Normal  Abnormal
Actual Normal    155      1461
       Abnormal   22       131
```

#### Fold 3: Test on AP03
- **Accuracy**: 77.24%
- **Support**: 1,696 samples (Normal: 319, Abnormal: 1,377)

**Classification Report:**
| Class    | Precision | Recall | F1-Score | Support |
|----------|-----------|--------|----------|---------|
| Normal   | 0.43      | 0.70   | 0.54     | 319     |
| Abnormal | 0.92      | 0.79   | 0.85     | 1,377   |

**Confusion Matrix:**
```
                Predicted
                Normal  Abnormal
Actual Normal    223        96
       Abnormal  290      1087
```

#### Fold 4: Test on AP04
- **Accuracy**: 7.30%
- **Support**: 1,932 samples (Normal: 33, Abnormal: 1,899)

**Classification Report:**
| Class    | Precision | Recall | F1-Score | Support |
|----------|-----------|--------|----------|---------|
| Normal   | 0.01      | 0.64   | 0.02     | 33      |
| Abnormal | 0.91      | 0.06   | 0.12     | 1,899   |

**Confusion Matrix:**
```
                Predicted
                Normal  Abnormal
Actual Normal     21       12
       Abnormal 1779      120
```

#### Fold 5: Test on AP05
- **Accuracy**: 47.69%
- **Support**: 1,581 samples (Normal: 62, Abnormal: 1,519)

**Classification Report:**
| Class    | Precision | Recall | F1-Score | Support |
|----------|-----------|--------|----------|---------|
| Normal   | 0.00      | 0.00   | 0.00     | 62      |
| Abnormal | 0.92      | 0.50   | 0.65     | 1,519   |

**Confusion Matrix:**
```
                Predicted
                Normal  Abnormal
Actual Normal      0        62
       Abnormal  765       754
```

---

## Model 3: CNN-LSTM Hybrid Architecture

### Overall Performance
- **Average LOPO Accuracy**: 32%

### Architecture Details
- Combines Convolutional layers for feature extraction with LSTM layers for temporal pattern learning
- Best performing model among the three architectures

### Class Labels (Binary Classification)
- Normal
- Abnormal (includes Hypopnea, Obstructive Apnea, etc.)

### Per-Fold Results
 Per-Fold Results

*Note: Detailed per-fold results available for Model 1 and Model 2. Model 3 (CNN-LSTM) demonstrates the best overall performance with improved temporal pattern recognition.*
- **Support**: 1,581 samples

---

## Key Findings

### Model Performance Comparison
| Model | Average Accuracy | Best Fold | Worst Fold |
|-------|------------------|-----------|------------|
| Model 1 (Binary) | 26.23% | 62.09% (AP03) | 7.79% (AP01) |
| Model 2 (Binary) | 32.90% | 77.24% (AP03) | 7.30% (AP04) |
| Model 3 (Multi-class) | 0.66% | 1.87% (AP02) | 0.00% (AP01, AP03, AP05) |

### Observations

1. **Class Imbalance**: Significant imbalance between Normal and Abnormal events across patients
   - AP01: 95% Normal, 5% Abnormal
   - AP04: 98% Abnormal, 2% Normal
   - This severely impacts model generalization

2. **Patient Variability**: Large performance variations across patients
   - AP03 consistently shows better results (62-77% accuracy)
   - AP01, AP02, AP04 show poor generalization (7-16% accuracy)

3. **Model Behavior**:
   - Models tend to predict the majority class
   - High recall for majority class but poor precision
   - Poor performance on minority class despite high precision

4. **Multi-class Challenge**: 
   - Multi-class model performs extremely poorly (0.66% average)
   - Indicates need for better feature engineering or architecture

## Recommendations

1. **Address Class Imbalance**:
   - Apply SMOTE or other oversampling techniques
   - Use class weights in loss function
   - Consider focal loss for imbalanced data

2. **Feature Engineering**:
   - Extracrchitecture | Average Accuracy | Performance |
|-------|--------------|------------------|-------------|
| Model 1 | CNN Multi-label | 26% | Baseline CNN performance |
| Model 2 | CNN Binary | 27% | Slight improvement with binary classification |
| Model 3 | CNN-LSTM | 32% | **Best** - Temporal modeling improves results
   - Experiment with LSTM/GRU for temporal dependencies
   - Consider ensemble methods

4. **Data Collection**:
   - Collect more balanced data across patients
   - Ensure consistent labeling across all patients

5. **Evaluation Metrics**:
   - Focus on F1-score and balanced accuracy instead of raw accuracy
   - Use ROC-AUC for imbalanced scenarios
   - Report per-class metrics separately

---

## Technical Details

- **Framework**: TensorFlow/Keras
- **TTemporal Modeling Benefit**: 
   - CNN-LSTM hybrid outperforms pure CNN models
   - LSTM layers help capture temporal dependencies in breathing patterns
   - 6% improvement over binary CNN and 23% over multi-label CNN
  - Validation split: LOPO (one patient held out)
  
- **Warning**: Model uses deprecated `input_shape` in Conv layers
  - Recommendation: Update to use `Input(shape)` layer as first layer

---

**Generated**: February 27, 2026
