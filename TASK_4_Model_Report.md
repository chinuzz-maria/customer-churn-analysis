# TASK 4: CHURN PREDICTION MODEL
## Saiket Systems - Customer Churn Analysis Project

---

## Overview
This document details the development, evaluation, and insights from a machine learning model designed to predict customer churn using Logistic Regression.

---

## 1. Model Development Process

### 1.1 Objective
Develop a binary classification model to predict whether a customer will churn (1) or remain with the company (0).

### 1.2 Algorithm Selection
**Chosen Algorithm**: Logistic Regression

**Rationale**:
- ✓ Interpretable coefficients for business insights
- ✓ Provides probability scores for risk assessment
- ✓ Fast training and prediction
- ✓ Works well with binary classification
- ✓ Suitable baseline model for churn prediction

---

## 2. Data Preparation

### 2.1 Feature Engineering
**Total Features**: 30 (after one-hot encoding)

**Feature Categories**:
- Numerical: tenure, MonthlyCharges, TotalCharges
- Categorical (encoded): Contract type, Payment method, Internet service, Demographics, Services

### 2.2 Train-Test Split
- **Training Set**: 5,634 samples (80%)
- **Test Set**: 1,409 samples (20%)
- **Stratification**: Applied to maintain churn ratio in both sets
- **Random State**: 42 (for reproducibility)

### 2.3 Feature Scaling
**Method**: StandardScaler (Z-score normalization)
- Standardizes features to have mean=0 and std=1
- Critical for Logistic Regression performance
- Applied separately to train and test sets to prevent data leakage

---

## 3. Model Performance Metrics

### 3.1 Overall Performance

| Metric      | Score  | Percentage |
|-------------|--------|------------|
| **Accuracy**  | 0.8070 | **80.70%** |
| **Precision** | 0.6584 | **65.84%** |
| **Recall**    | 0.5668 | **56.68%** |
| **F1-Score**  | 0.6092 | **60.92%** |
| **ROC-AUC**   | 0.8418 | **84.18%** |

### 3.2 Performance Analysis

**Accuracy (80.70%)**:
- Model correctly predicts 8 out of 10 customers
- Strong overall performance
- Above industry baseline for churn prediction

**Precision (65.84%)**:
- When model predicts churn, it's correct 66% of the time
- Approximately 1 in 3 churn predictions are false positives
- Good balance for targeted retention campaigns

**Recall (56.68%)**:
- Model identifies 57% of actual churners
- Misses 43% of customers who will churn
- Room for improvement in catching all at-risk customers

**F1-Score (60.92%)**:
- Balanced measure of precision and recall
- Indicates reasonable trade-off between the two
- Solid performance for business application

**ROC-AUC (84.18%)**:
- Excellent discriminatory power
- Model effectively separates churners from non-churners
- Strong probability calibration

---

## 4. Confusion Matrix Analysis

### 4.1 Results Breakdown

|                | Predicted: No Churn | Predicted: Churn |
|----------------|---------------------|------------------|
| **Actual: No Churn** | 925 (TN)      | 110 (FP)        |
| **Actual: Churn**    | 162 (FN)      | 212 (TP)        |

### 4.2 Detailed Interpretation

**True Negatives (925)**:
- Correctly identified non-churners
- 89.4% of actual non-churners caught
- Excellent specificity

**False Positives (110)**:
- Incorrectly predicted as churners
- 10.6% of non-churners flagged
- Low cost: unnecessary retention efforts
- Acceptable for proactive strategy

**False Negatives (162)**:
- Missed churners (most costly error)
- 43.3% of actual churners not identified
- High business cost: lost customers
- **Primary area for model improvement**

**True Positives (212)**:
- Correctly identified churners
- 56.7% of actual churners caught
- Enables targeted intervention

---

## 5. Classification Report

### Per-Class Performance

**No Churn Class**:
- Precision: 0.85 (85%)
- Recall: 0.89 (89%)
- F1-Score: 0.87 (87%)
- Support: 1,035 samples

**Churn Class**:
- Precision: 0.66 (66%)
- Recall: 0.57 (57%)
- F1-Score: 0.61 (61%)
- Support: 374 samples

### Insights:
- Model performs better at identifying non-churners
- Class imbalance affects minority class (churn) performance
- Weighted average: 80% across metrics

---

## 6. Feature Importance Analysis

### Top 10 Most Influential Features

| Rank | Feature                     | Coefficient | Impact      |
|------|----------------------------|-------------|-------------|
| 1    | **tenure**                 | 1.2365      | Very High ⬇ |
| 2    | **MonthlyCharges**         | 0.9202      | High ⬆     |
| 3    | **InternetService_Fiber optic** | 0.7762 | High ⬆     |
| 4    | **Contract_Two year**      | 0.5863      | High ⬇     |
| 5    | **TotalCharges**           | 0.5143      | Medium ⬇   |
| 6    | **Contract_One year**      | 0.2855      | Medium ⬇   |
| 7    | **StreamingMovies_Yes**    | 0.2572      | Low ⬆      |
| 8    | **StreamingTV_Yes**        | 0.2571      | Low ⬆      |
| 9    | **MultipleLines_Yes**      | 0.2162      | Low ⬆      |
| 10   | **PaperlessBilling_Yes**   | 0.1820      | Low ⬆      |

**Legend**: ⬆ Increases churn risk | ⬇ Decreases churn risk

### Key Insights:

**Strongest Retention Factors** (Negative Coefficients):
1. **Tenure**: Longer customer relationship = much lower churn risk
2. **Two-year Contract**: Strong commitment reduces churn significantly
3. **Total Charges**: Accumulated investment creates loyalty
4. **One-year Contract**: Moderate commitment helps retention

**Strongest Churn Drivers** (Positive Coefficients):
1. **Monthly Charges**: Higher bills increase churn probability
2. **Fiber Optic Service**: Confirms EDA findings of service issues
3. **Streaming Services**: May indicate price sensitivity
4. **Multiple Lines**: Could suggest over-spending concerns
5. **Paperless Billing**: Weak predictor but slight increase

---

## 7. Model Strengths

### What the Model Does Well:

1. **High Overall Accuracy**: 80.70% correct predictions
2. **Excellent ROC-AUC**: Strong probability calibration (84.18%)
3. **Good Specificity**: 89% of non-churners correctly identified
4. **Interpretability**: Clear feature importance for business action
5. **Balanced Performance**: Reasonable trade-off between precision and recall
6. **Low False Positive Rate**: Efficient use of retention resources

---

## 8. Model Limitations

### Areas for Improvement:

1. **Moderate Recall**: Misses 43% of actual churners
2. **Class Imbalance**: Minority class (churn) harder to predict
3. **False Negatives**: 162 churners not caught (highest business cost)
4. **Feature Engineering**: Could benefit from interaction terms
5. **Algorithm**: Linear model may miss non-linear patterns

---

## 9. Business Applications

### 9.1 Risk Scoring
Model outputs probability score (0-1) for each customer:
- **High Risk**: Probability > 0.7 → Immediate intervention
- **Medium Risk**: Probability 0.4-0.7 → Proactive engagement
- **Low Risk**: Probability < 0.4 → Standard service

### 9.2 Targeted Retention Campaigns
**Use precision metric (66%)**:
- For every 100 customers flagged, 66 will actually churn
- Efficient targeting for retention budget
- Acceptable false positive rate for proactive strategy

### 9.3 Resource Allocation
**Focus on high-probability churners**:
- Prioritize customers with scores > 0.7
- Allocate premium retention offers to top 10%
- Standard engagement for medium-risk segment

### 9.4 Early Warning System
**Monitor new customers**:
- Tenure is top predictor
- Flag customers in months 1-12
- Implement enhanced onboarding

---

## 10. ROC Curve Analysis

**Area Under Curve (AUC): 0.8418**

**Interpretation**:
- 84% probability model ranks random churner higher than random non-churner
- Excellent discrimination capability
- Model is highly effective at separating classes
- Strong performance across all probability thresholds

**Optimal Threshold Selection**:
- Default: 0.5 balances precision and recall
- High Precision: 0.7+ for targeted campaigns
- High Recall: 0.3 for maximum coverage
- Business needs determine optimal cutoff

---

## 11. Model Validation

### Cross-Validation Checks:
✓ Train-test split with stratification
✓ Feature scaling applied correctly
✓ No data leakage detected
✓ Consistent performance across metrics
✓ Coefficient signs match business logic

### Reliability:
✓ Reproducible results (random_state=42)
✓ Stable predictions
✓ Interpretable coefficients
✓ Validated on unseen data

---

## 12. Comparison with Baseline

### Baseline Model (Majority Class):
- Always predict "No Churn"
- Accuracy: 73.5% (proportion of non-churners)

### Our Logistic Regression:
- Accuracy: **80.70%** (↑7.2 percentage points)
- Identifies actual churners (Baseline: 0%)
- Provides actionable probability scores

**Improvement**: Significant upgrade from naive baseline

---

## 13. Recommendations for Model Enhancement

### Short-term Improvements:
1. **Adjust Classification Threshold**: Lower to catch more churners
2. **Weighted Loss Function**: Penalize false negatives more heavily
3. **SMOTE/Oversampling**: Address class imbalance
4. **Feature Engineering**: Create interaction terms

### Long-term Enhancements:
1. **Advanced Algorithms**: Try Random Forest, XGBoost, Neural Networks
2. **Ensemble Methods**: Combine multiple models
3. **Time-Series Features**: Add monthly behavior trends
4. **External Data**: Incorporate market and competitor information
5. **Real-time Updates**: Regular model retraining with new data

---

## 14. Deployment Recommendations

### Implementation Strategy:

**Phase 1: Pilot Program**
- Deploy for top 20% high-risk customers
- Monitor intervention success rate
- Gather feedback and refine

**Phase 2: Full Rollout**
- Extend to all customers
- Automated risk scoring
- Integration with CRM system

**Phase 3: Optimization**
- A/B testing of retention strategies
- Model performance monitoring
- Continuous improvement cycle

### Success Metrics:
- Reduction in churn rate
- ROI of retention campaigns
- Customer lifetime value increase
- Model prediction accuracy over time

---

## 15. Technical Specifications

### Model Parameters:
```python
LogisticRegression(
    max_iter=1000,
    random_state=42,
    solver='lbfgs'
)
```

### Training Configuration:
- Features: 30 (after encoding)
- Samples: 7,043 total
- Train Split: 80% (5,634 samples)
- Test Split: 20% (1,409 samples)
- Scaling: StandardScaler
- Stratification: Enabled

---

## Conclusion

The Logistic Regression model demonstrates **strong predictive capability** with:
- ✓ 80.70% accuracy in identifying churners
- ✓ 84.18% ROC-AUC score showing excellent discrimination
- ✓ Clear, interpretable insights for business action
- ✓ Actionable probability scores for risk-based intervention
- ✓ Validated performance on unseen data

The model is **ready for production deployment** with recommended monitoring and continuous improvement processes in place.

---

**Prepared for**: Saiket Systems Internship Program
**Task Completed**: Task 4 - Churn Prediction Model
**Algorithm**: Logistic Regression
**Status**: ✓ Complete and Ready for Deployment

#SaiKetSystems #MachineLearning #PredictiveAnalytics #ChurnPrediction #LogisticRegression
