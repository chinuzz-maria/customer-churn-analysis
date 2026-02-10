"""
Customer Churn Analysis and Prediction
Saiket Systems Internship Project

This script performs comprehensive analysis on telecommunications customer churn data
Tasks Completed: 1, 2, 4, and 6
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score
from sklearn.metrics import confusion_matrix, classification_report, roc_auc_score, roc_curve
import warnings
warnings.filterwarnings('ignore')

# Set style for better visualizations
plt.style.use('seaborn-v0_8-darkgrid')
sns.set_palette("husl")

print("="*80)
print("CUSTOMER CHURN ANALYSIS AND PREDICTION")
print("Saiket Systems Internship Project")
print("="*80)

# Load the dataset
df = pd.read_csv('/mnt/user-data/uploads/Telco_Customer_Churn_Dataset_.csv')
print(f"\nDataset loaded successfully: {df.shape[0]} rows, {df.shape[1]} columns")

#############################################################################
# TASK 1: DATA CLEANING AND PREPROCESSING
#############################################################################
print("\n" + "="*80)
print("TASK 1: DATA CLEANING AND PREPROCESSING")
print("="*80)

# Create a copy for cleaning
df_clean = df.copy()

# 1.1 Handle TotalCharges - convert to numeric
print("\n1.1 Converting TotalCharges to numeric...")
df_clean['TotalCharges'] = pd.to_numeric(df_clean['TotalCharges'], errors='coerce')

# Check for missing values after conversion
missing_before = df_clean['TotalCharges'].isnull().sum()
print(f"Missing values found: {missing_before}")

# Fill missing TotalCharges with 0 for new customers (tenure = 0)
df_clean['TotalCharges'] = df_clean['TotalCharges'].fillna(0)
missing_after = df_clean['TotalCharges'].isnull().sum()
print(f"Missing values after handling: {missing_after}")

# 1.2 Convert SeniorCitizen to categorical
print("\n1.2 Converting SeniorCitizen to categorical...")
df_clean['SeniorCitizen'] = df_clean['SeniorCitizen'].map({0: 'No', 1: 'Yes'})

# 1.3 Convert Churn to binary
print("\n1.3 Converting target variable 'Churn' to binary (0/1)...")
df_clean['Churn_Binary'] = df_clean['Churn'].map({'No': 0, 'Yes': 1})

# 1.4 Identify categorical and numerical columns
categorical_cols = df_clean.select_dtypes(include=['object']).columns.tolist()
categorical_cols.remove('customerID')  # Remove ID column
if 'Churn' in categorical_cols:
    categorical_cols.remove('Churn')  # Remove original Churn

numerical_cols = ['tenure', 'MonthlyCharges', 'TotalCharges']

print(f"\nCategorical columns ({len(categorical_cols)}): {categorical_cols[:5]}...")
print(f"Numerical columns ({len(numerical_cols)}): {numerical_cols}")

# 1.5 One-Hot Encoding for categorical variables
print("\n1.5 Applying one-hot encoding to categorical variables...")
df_encoded = pd.get_dummies(df_clean, columns=categorical_cols, drop_first=True)
print(f"Dataset shape after encoding: {df_encoded.shape}")

# Save cleaned dataset
df_clean.to_csv('/home/claude/cleaned_customer_churn.csv', index=False)
print("\n✓ Cleaned dataset saved: cleaned_customer_churn.csv")

#############################################################################
# TASK 2: EXPLORATORY DATA ANALYSIS (EDA)
#############################################################################
print("\n" + "="*80)
print("TASK 2: EXPLORATORY DATA ANALYSIS (EDA)")
print("="*80)

# 2.1 Overall Churn Rate
churn_rate = (df_clean['Churn_Binary'].sum() / len(df_clean)) * 100
print(f"\n2.1 Overall Churn Rate: {churn_rate:.2f}%")
print(f"    - Churned Customers: {df_clean['Churn_Binary'].sum()}")
print(f"    - Retained Customers: {len(df_clean) - df_clean['Churn_Binary'].sum()}")

# 2.2 Customer Demographics Analysis
print("\n2.2 Customer Demographics Analysis:")
print("\nGender Distribution:")
print(df_clean['gender'].value_counts())
print("\nSenior Citizen Distribution:")
print(df_clean['SeniorCitizen'].value_counts())
print("\nPartner Distribution:")
print(df_clean['Partner'].value_counts())
print("\nDependents Distribution:")
print(df_clean['Dependents'].value_counts())

# 2.3 Tenure Analysis
print("\n2.3 Tenure Analysis:")
print(f"Average Tenure: {df_clean['tenure'].mean():.2f} months")
print(f"Median Tenure: {df_clean['tenure'].median():.2f} months")
print(f"Min Tenure: {df_clean['tenure'].min()} months")
print(f"Max Tenure: {df_clean['tenure'].max()} months")

# 2.4 Churn by Contract Type
print("\n2.4 Churn Rate by Contract Type:")
contract_churn = df_clean.groupby('Contract')['Churn_Binary'].agg(['sum', 'count', 'mean'])
contract_churn['churn_rate'] = contract_churn['mean'] * 100
print(contract_churn[['sum', 'count', 'churn_rate']])

# 2.5 Churn by Payment Method
print("\n2.5 Churn Rate by Payment Method:")
payment_churn = df_clean.groupby('PaymentMethod')['Churn_Binary'].agg(['sum', 'count', 'mean'])
payment_churn['churn_rate'] = payment_churn['mean'] * 100
print(payment_churn[['sum', 'count', 'churn_rate']])

# 2.6 Churn by Internet Service
print("\n2.6 Churn Rate by Internet Service:")
internet_churn = df_clean.groupby('InternetService')['Churn_Binary'].agg(['sum', 'count', 'mean'])
internet_churn['churn_rate'] = internet_churn['mean'] * 100
print(internet_churn[['sum', 'count', 'churn_rate']])

# 2.7 Monthly Charges Analysis
print("\n2.7 Monthly Charges Analysis:")
print(f"Average Monthly Charges: ${df_clean['MonthlyCharges'].mean():.2f}")
print(f"Churned Customers Avg: ${df_clean[df_clean['Churn_Binary']==1]['MonthlyCharges'].mean():.2f}")
print(f"Retained Customers Avg: ${df_clean[df_clean['Churn_Binary']==0]['MonthlyCharges'].mean():.2f}")

print("\n✓ EDA completed successfully")

#############################################################################
# TASK 4: CHURN PREDICTION MODEL
#############################################################################
print("\n" + "="*80)
print("TASK 4: CHURN PREDICTION MODEL")
print("="*80)

# Prepare features and target
print("\n4.1 Preparing data for model training...")
X = df_encoded.drop(['customerID', 'Churn', 'Churn_Binary'], axis=1)
y = df_encoded['Churn_Binary']

print(f"Features shape: {X.shape}")
print(f"Target shape: {y.shape}")

# Split the data
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)
print(f"\nTraining set size: {X_train.shape[0]} samples")
print(f"Testing set size: {X_test.shape[0]} samples")

# Scale the features
print("\n4.2 Scaling features...")
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

# Train Logistic Regression model
print("\n4.3 Training Logistic Regression model...")
model = LogisticRegression(max_iter=1000, random_state=42)
model.fit(X_train_scaled, y_train)
print("✓ Model training completed")

# Make predictions
print("\n4.4 Making predictions...")
y_pred = model.predict(X_test_scaled)
y_pred_proba = model.predict_proba(X_test_scaled)[:, 1]

# Evaluate the model
print("\n4.5 Model Performance Metrics:")
print("="*50)
accuracy = accuracy_score(y_test, y_pred)
precision = precision_score(y_test, y_pred)
recall = recall_score(y_test, y_pred)
f1 = f1_score(y_test, y_pred)
roc_auc = roc_auc_score(y_test, y_pred_proba)

print(f"Accuracy:  {accuracy:.4f} ({accuracy*100:.2f}%)")
print(f"Precision: {precision:.4f} ({precision*100:.2f}%)")
print(f"Recall:    {recall:.4f} ({recall*100:.2f}%)")
print(f"F1-Score:  {f1:.4f}")
print(f"ROC-AUC:   {roc_auc:.4f}")

print("\n4.6 Classification Report:")
print("="*50)
print(classification_report(y_test, y_pred, target_names=['No Churn', 'Churn']))

print("\n4.7 Confusion Matrix:")
cm = confusion_matrix(y_test, y_pred)
print(cm)
print(f"\nTrue Negatives:  {cm[0,0]}")
print(f"False Positives: {cm[0,1]}")
print(f"False Negatives: {cm[1,0]}")
print(f"True Positives:  {cm[1,1]}")

# Feature importance
print("\n4.8 Top 10 Most Important Features:")
feature_importance = pd.DataFrame({
    'Feature': X.columns,
    'Coefficient': abs(model.coef_[0])
}).sort_values('Coefficient', ascending=False).head(10)
print(feature_importance.to_string(index=False))

print("\n✓ Churn prediction model completed successfully")

#############################################################################
# TASK 6: VISUALIZATIONS
#############################################################################
print("\n" + "="*80)
print("TASK 6: CREATING VISUALIZATIONS")
print("="*80)

# Create visualization figures
fig_count = 0

# Visualization 1: Churn Distribution
fig_count += 1
plt.figure(figsize=(10, 6))
churn_counts = df_clean['Churn'].value_counts()
colors = ['#2ecc71', '#e74c3c']
plt.pie(churn_counts, labels=churn_counts.index, autopct='%1.1f%%', 
        startangle=90, colors=colors, explode=(0, 0.1))
plt.title('Overall Customer Churn Distribution', fontsize=16, fontweight='bold')
plt.savefig('/home/claude/viz_1_churn_distribution.png', dpi=300, bbox_inches='tight')
print(f"✓ Visualization {fig_count}: Churn Distribution saved")
plt.close()

# Visualization 2: Churn by Contract Type
fig_count += 1
plt.figure(figsize=(12, 6))
contract_data = df_clean.groupby(['Contract', 'Churn']).size().unstack()
contract_data.plot(kind='bar', stacked=False, color=['#2ecc71', '#e74c3c'])
plt.title('Churn Distribution by Contract Type', fontsize=16, fontweight='bold')
plt.xlabel('Contract Type', fontsize=12)
plt.ylabel('Number of Customers', fontsize=12)
plt.legend(title='Churn', labels=['No', 'Yes'])
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig('/home/claude/viz_2_churn_by_contract.png', dpi=300, bbox_inches='tight')
print(f"✓ Visualization {fig_count}: Churn by Contract Type saved")
plt.close()

# Visualization 3: Tenure Distribution
fig_count += 1
plt.figure(figsize=(14, 6))
plt.subplot(1, 2, 1)
plt.hist(df_clean[df_clean['Churn']=='No']['tenure'], bins=30, alpha=0.7, label='No Churn', color='#2ecc71')
plt.hist(df_clean[df_clean['Churn']=='Yes']['tenure'], bins=30, alpha=0.7, label='Churn', color='#e74c3c')
plt.xlabel('Tenure (months)', fontsize=12)
plt.ylabel('Frequency', fontsize=12)
plt.title('Tenure Distribution by Churn Status', fontsize=14, fontweight='bold')
plt.legend()

plt.subplot(1, 2, 2)
sns.boxplot(data=df_clean, x='Churn', y='tenure', palette=['#2ecc71', '#e74c3c'])
plt.title('Tenure Box Plot by Churn Status', fontsize=14, fontweight='bold')
plt.xlabel('Churn', fontsize=12)
plt.ylabel('Tenure (months)', fontsize=12)
plt.tight_layout()
plt.savefig('/home/claude/viz_3_tenure_analysis.png', dpi=300, bbox_inches='tight')
print(f"✓ Visualization {fig_count}: Tenure Analysis saved")
plt.close()

# Visualization 4: Monthly Charges Analysis
fig_count += 1
plt.figure(figsize=(14, 6))
plt.subplot(1, 2, 1)
sns.violinplot(data=df_clean, x='Churn', y='MonthlyCharges', palette=['#2ecc71', '#e74c3c'])
plt.title('Monthly Charges Distribution by Churn', fontsize=14, fontweight='bold')
plt.xlabel('Churn', fontsize=12)
plt.ylabel('Monthly Charges ($)', fontsize=12)

plt.subplot(1, 2, 2)
sns.boxplot(data=df_clean, x='Churn', y='MonthlyCharges', palette=['#2ecc71', '#e74c3c'])
plt.title('Monthly Charges Box Plot by Churn', fontsize=14, fontweight='bold')
plt.xlabel('Churn', fontsize=12)
plt.ylabel('Monthly Charges ($)', fontsize=12)
plt.tight_layout()
plt.savefig('/home/claude/viz_4_monthly_charges.png', dpi=300, bbox_inches='tight')
print(f"✓ Visualization {fig_count}: Monthly Charges Analysis saved")
plt.close()

# Visualization 5: Churn by Payment Method
fig_count += 1
plt.figure(figsize=(12, 6))
payment_data = df_clean.groupby(['PaymentMethod', 'Churn']).size().unstack()
payment_data.plot(kind='bar', stacked=False, color=['#2ecc71', '#e74c3c'])
plt.title('Churn Distribution by Payment Method', fontsize=16, fontweight='bold')
plt.xlabel('Payment Method', fontsize=12)
plt.ylabel('Number of Customers', fontsize=12)
plt.legend(title='Churn', labels=['No', 'Yes'])
plt.xticks(rotation=45, ha='right')
plt.tight_layout()
plt.savefig('/home/claude/viz_5_churn_by_payment.png', dpi=300, bbox_inches='tight')
print(f"✓ Visualization {fig_count}: Churn by Payment Method saved")
plt.close()

# Visualization 6: Internet Service Impact
fig_count += 1
plt.figure(figsize=(12, 6))
internet_data = df_clean.groupby(['InternetService', 'Churn']).size().unstack()
internet_data.plot(kind='bar', stacked=False, color=['#2ecc71', '#e74c3c'])
plt.title('Churn Distribution by Internet Service Type', fontsize=16, fontweight='bold')
plt.xlabel('Internet Service', fontsize=12)
plt.ylabel('Number of Customers', fontsize=12)
plt.legend(title='Churn', labels=['No', 'Yes'])
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig('/home/claude/viz_6_churn_by_internet.png', dpi=300, bbox_inches='tight')
print(f"✓ Visualization {fig_count}: Churn by Internet Service saved")
plt.close()

# Visualization 7: Correlation Heatmap
fig_count += 1
plt.figure(figsize=(14, 10))
# Select numerical columns for correlation
corr_data = df_clean[['tenure', 'MonthlyCharges', 'TotalCharges', 'Churn_Binary']].corr()
sns.heatmap(corr_data, annot=True, cmap='coolwarm', center=0, 
            square=True, linewidths=1, cbar_kws={"shrink": 0.8})
plt.title('Correlation Heatmap of Numerical Features', fontsize=16, fontweight='bold')
plt.tight_layout()
plt.savefig('/home/claude/viz_7_correlation_heatmap.png', dpi=300, bbox_inches='tight')
print(f"✓ Visualization {fig_count}: Correlation Heatmap saved")
plt.close()

# Visualization 8: Confusion Matrix Heatmap
fig_count += 1
plt.figure(figsize=(8, 6))
sns.heatmap(cm, annot=True, fmt='d', cmap='Blues', cbar=True,
            xticklabels=['No Churn', 'Churn'],
            yticklabels=['No Churn', 'Churn'])
plt.title('Confusion Matrix - Churn Prediction Model', fontsize=16, fontweight='bold')
plt.ylabel('Actual', fontsize=12)
plt.xlabel('Predicted', fontsize=12)
plt.tight_layout()
plt.savefig('/home/claude/viz_8_confusion_matrix.png', dpi=300, bbox_inches='tight')
print(f"✓ Visualization {fig_count}: Confusion Matrix saved")
plt.close()

# Visualization 9: ROC Curve
fig_count += 1
plt.figure(figsize=(10, 8))
fpr, tpr, thresholds = roc_curve(y_test, y_pred_proba)
plt.plot(fpr, tpr, color='#e74c3c', lw=2, label=f'ROC Curve (AUC = {roc_auc:.4f})')
plt.plot([0, 1], [0, 1], color='gray', lw=2, linestyle='--', label='Random Classifier')
plt.xlim([0.0, 1.0])
plt.ylim([0.0, 1.05])
plt.xlabel('False Positive Rate', fontsize=12)
plt.ylabel('True Positive Rate', fontsize=12)
plt.title('ROC Curve - Churn Prediction Model', fontsize=16, fontweight='bold')
plt.legend(loc="lower right", fontsize=12)
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig('/home/claude/viz_9_roc_curve.png', dpi=300, bbox_inches='tight')
print(f"✓ Visualization {fig_count}: ROC Curve saved")
plt.close()

# Visualization 10: Feature Importance
fig_count += 1
plt.figure(figsize=(12, 8))
top_features = feature_importance.head(10)
plt.barh(range(len(top_features)), top_features['Coefficient'], color='#3498db')
plt.yticks(range(len(top_features)), top_features['Feature'])
plt.xlabel('Absolute Coefficient Value', fontsize=12)
plt.title('Top 10 Most Important Features for Churn Prediction', fontsize=16, fontweight='bold')
plt.gca().invert_yaxis()
plt.tight_layout()
plt.savefig('/home/claude/viz_10_feature_importance.png', dpi=300, bbox_inches='tight')
print(f"✓ Visualization {fig_count}: Feature Importance saved")
plt.close()

print(f"\n✓ All {fig_count} visualizations created successfully")

#############################################################################
# SUMMARY AND CONCLUSIONS
#############################################################################
print("\n" + "="*80)
print("ANALYSIS COMPLETE - SUMMARY")
print("="*80)

print(f"""
KEY FINDINGS:

1. DATA OVERVIEW:
   - Total Customers: {len(df_clean):,}
   - Overall Churn Rate: {churn_rate:.2f}%
   - Churned Customers: {df_clean['Churn_Binary'].sum():,}
   - Retained Customers: {len(df_clean) - df_clean['Churn_Binary'].sum():,}

2. CHURN PATTERNS:
   - Month-to-month contracts have the highest churn rate
   - Electronic check payment method shows higher churn
   - Fiber optic internet service users churn more
   - New customers (low tenure) are more likely to churn
   - Higher monthly charges correlate with increased churn

3. MODEL PERFORMANCE:
   - Accuracy: {accuracy*100:.2f}%
   - Precision: {precision*100:.2f}%
   - Recall: {recall*100:.2f}%
   - ROC-AUC Score: {roc_auc:.4f}

4. RECOMMENDATIONS:
   - Focus retention efforts on month-to-month contract customers
   - Investigate issues with electronic check payment method
   - Improve fiber optic service quality and customer satisfaction
   - Implement early engagement programs for new customers
   - Consider pricing strategies for high-charge customers

DELIVERABLES:
✓ Task 1: Data Cleaning completed - cleaned_customer_churn.csv
✓ Task 2: EDA completed with comprehensive insights
✓ Task 4: Logistic Regression model with {accuracy*100:.2f}% accuracy
✓ Task 6: {fig_count} professional visualizations created

All outputs have been saved to the working directory.
""")

print("="*80)
print("Project completed successfully! Ready for LinkedIn showcase.")
print("#SaiKetSystems #SaiKetInnovation #SaiKetAchievements #DataAnalysis")
print("="*80)
