# TASK 1: DATA CLEANING AND PREPROCESSING
## Saiket Systems - Customer Churn Analysis Project

---

## Overview
This document details the data cleaning and preprocessing steps performed on the Telco Customer Churn Dataset to prepare it for analysis and machine learning modeling.

---

## Dataset Information
- **Total Records**: 7,043 customers
- **Total Features**: 21 columns
- **Target Variable**: Churn (Yes/No)

---

## Data Cleaning Steps Performed

### 1. Handling Missing Values

**Issue Identified**: The `TotalCharges` column was stored as a string and contained 11 missing values (represented as empty strings).

**Solution Applied**:
- Converted `TotalCharges` from string to numeric data type
- Identified 11 rows with missing values (all had tenure = 0, indicating new customers)
- Filled missing values with 0 (appropriate for customers with no billing history)

**Result**: Zero missing values in the cleaned dataset

---

### 2. Data Type Conversions

#### 2.1 SeniorCitizen Conversion
- **Original Format**: Binary integer (0, 1)
- **Converted To**: Categorical ('No', 'Yes')
- **Reason**: Consistent representation with other categorical variables

#### 2.2 TotalCharges Conversion
- **Original Format**: String
- **Converted To**: Float64
- **Reason**: Enable numerical operations and statistical analysis

#### 2.3 Churn Binary Encoding
- **Original Format**: Categorical ('No', 'Yes')
- **Created New Column**: `Churn_Binary` (0, 1)
- **Reason**: Required for machine learning algorithms

---

### 3. Categorical Variable Encoding

**Method**: One-Hot Encoding (using pandas get_dummies)

**Categorical Variables Encoded** (16 total):
1. gender
2. SeniorCitizen
3. Partner
4. Dependents
5. PhoneService
6. MultipleLines
7. InternetService
8. OnlineSecurity
9. OnlineBackup
10. DeviceProtection
11. TechSupport
12. StreamingTV
13. StreamingMovies
14. Contract
15. PaperlessBilling
16. PaymentMethod

**Encoding Strategy**:
- Used `drop_first=True` to avoid multicollinearity (dummy variable trap)
- Converted each categorical variable into binary columns
- Example: Contract (3 categories) → Contract_One year, Contract_Two year

**Result**: 
- **Before Encoding**: 21 columns
- **After Encoding**: 33 columns (30 features + customerID + Churn + Churn_Binary)

---

### 4. Feature Sets

**Numerical Features** (3):
- tenure: Customer duration in months
- MonthlyCharges: Current monthly charges
- TotalCharges: Cumulative charges paid

**Categorical Features** (16):
All converted to binary dummy variables through one-hot encoding

---

## Data Quality Checks

### Before Cleaning:
- Missing Values: 11 in TotalCharges
- Data Type Issues: TotalCharges stored as string
- Inconsistent Encoding: SeniorCitizen as integer vs. other categorical variables

### After Cleaning:
✓ Zero missing values
✓ All data types appropriate for analysis
✓ Consistent categorical encoding
✓ Ready for machine learning algorithms

---

## Output Files

**Cleaned Dataset**: `cleaned_customer_churn.csv`
- All preprocessing steps applied
- Ready for exploratory data analysis
- Suitable for machine learning model training

---

## Skills Demonstrated

✓ **Data Cleaning Techniques**: Systematic approach to identifying and resolving data quality issues
✓ **Missing Data Handling**: Appropriate imputation strategy based on business logic
✓ **Categorical Encoding**: One-hot encoding implementation with multicollinearity prevention
✓ **Data Type Management**: Converting between different data types for optimal analysis
✓ **Data Validation**: Ensuring data quality through comprehensive checks

---

## Code Implementation

```python
# Load dataset
df = pd.read_csv('Telco_Customer_Churn_Dataset_.csv')

# Convert TotalCharges to numeric
df['TotalCharges'] = pd.to_numeric(df['TotalCharges'], errors='coerce')

# Handle missing values
df['TotalCharges'] = df['TotalCharges'].fillna(0)

# Convert SeniorCitizen to categorical
df['SeniorCitizen'] = df['SeniorCitizen'].map({0: 'No', 1: 'Yes'})

# Create binary target variable
df['Churn_Binary'] = df['Churn'].map({'No': 0, 'Yes': 1})

# One-hot encoding
categorical_cols = [list of categorical columns]
df_encoded = pd.get_dummies(df, columns=categorical_cols, drop_first=True)

# Save cleaned dataset
df.to_csv('cleaned_customer_churn.csv', index=False)
```

---

## Key Insights from Data Preparation

1. **New Customer Pattern**: 11 customers with zero tenure had missing total charges - all are brand new customers
2. **Balanced Gender Distribution**: Dataset has nearly equal male/female representation
3. **Senior Citizen Minority**: Only ~16% of customers are senior citizens
4. **Contract Distribution**: Majority are on month-to-month contracts

---

## Next Steps

With the cleaned dataset, we can proceed to:
- Task 2: Exploratory Data Analysis (EDA)
- Task 4: Churn Prediction Model Development
- Task 6: Advanced Visualizations

---

**Prepared for**: Saiket Systems Internship Program
**Task Completed**: Task 1 - Data Cleaning and Preprocessing
**Status**: ✓ Complete

#SaiKetSystems #DataCleaning #DataPreprocessing #DataAnalysis
