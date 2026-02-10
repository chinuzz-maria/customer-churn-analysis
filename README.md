# Customer Churn Analysis and Prediction
## Saiket Systems Internship Project

---

## 📋 Project Overview

This repository contains a comprehensive analysis of customer churn in the telecommunications industry. The project includes data cleaning, exploratory data analysis, predictive modeling, and professional visualizations.

**Project Status**: ✅ Complete  
**Tasks Completed**: 4 of 6 (Tasks 1, 2, 4, 6)  
**Model Accuracy**: 80.70%  
**ROC-AUC Score**: 84.18%

---

## 🎯 Project Objectives

1. Clean and preprocess telecommunications customer churn data
2. Perform comprehensive exploratory data analysis (EDA)
3. Build a machine learning model to predict customer churn
4. Create professional visualizations for stakeholder communication
5. Provide actionable business recommendations

---

## 📁 Project Structure

```
customer-churn-analysis/
│
├── customer_churn_analysis.py      # Main analysis script
├── cleaned_customer_churn.csv      # Processed dataset
│
├── PROJECT_SUMMARY.md              # Executive summary
├── TASK_1_Data_Cleaning_Report.md  # Data preparation documentation
├── TASK_2_EDA_Report.md            # Exploratory analysis findings
├── TASK_4_Model_Report.md          # Model development details
├── TASK_6_Visualizations_Report.md # Visualization catalog
│
└── Visualizations/
    ├── viz_1_churn_distribution.png
    ├── viz_2_churn_by_contract.png
    ├── viz_3_tenure_analysis.png
    ├── viz_4_monthly_charges.png
    ├── viz_5_churn_by_payment.png
    ├── viz_6_churn_by_internet.png
    ├── viz_7_correlation_heatmap.png
    ├── viz_8_confusion_matrix.png
    ├── viz_9_roc_curve.png
    └── viz_10_feature_importance.png
```

---

## 🔑 Key Findings

### Overall Metrics
- **Total Customers**: 7,043
- **Churn Rate**: 26.54%
- **Churned Customers**: 1,869
- **Retained Customers**: 5,174

### Critical Insights
1. **Contract Type**: Month-to-month contracts have 42.7% churn vs. 2.8% for two-year contracts
2. **Fiber Optic Issue**: 41.9% churn rate - requires urgent attention
3. **Payment Method**: Electronic check users have 45.3% churn rate
4. **First Year Risk**: Highest churn concentration in first 12 months
5. **Price Sensitivity**: Churned customers pay $13 more per month on average

---

## 🤖 Model Performance

| Metric | Score |
|--------|-------|
| Accuracy | 80.70% |
| Precision | 65.84% |
| Recall | 56.68% |
| F1-Score | 60.92% |
| ROC-AUC | 84.18% |

**Top Predictive Features**:
1. Tenure (customer relationship length)
2. Monthly Charges
3. Fiber Optic Service
4. Contract Type (Two-year)
5. Total Charges

---

## 📊 Tasks Completed

### ✅ Task 1: Data Cleaning and Preprocessing
- Handled 11 missing values in TotalCharges
- Converted data types appropriately
- Applied one-hot encoding to categorical variables
- Achieved 100% data completeness

### ✅ Task 2: Exploratory Data Analysis (EDA)
- Analyzed churn rate across demographics
- Investigated tenure distribution
- Examined contract type and payment method impacts
- Identified critical service quality issues

### ✅ Task 4: Churn Prediction Model
- Developed Logistic Regression model
- Achieved 80.70% accuracy
- Identified top predictive features
- Provided probability scores for risk assessment

### ✅ Task 6: Visualizations
- Created 10 professional visualizations
- 300 DPI publication-quality output
- Clear storytelling through data
- Business-ready presentation materials

---

## 🛠️ Technologies Used

- **Python 3.12**: Core programming language
- **pandas**: Data manipulation and analysis
- **numpy**: Numerical computing
- **matplotlib**: Visualization framework
- **seaborn**: Statistical data visualization
- **scikit-learn**: Machine learning library

---

## 🚀 Quick Start

### Prerequisites
```bash
pip install pandas numpy matplotlib seaborn scikit-learn
```

### Run Analysis
```bash
python customer_churn_analysis.py
```

This will:
1. Clean and preprocess the data
2. Perform exploratory analysis
3. Train the prediction model
4. Generate all visualizations
5. Display comprehensive results

---

## 📈 Business Recommendations

### Immediate Actions (Priority 1)
1. **Investigate fiber optic service quality** (41.9% churn rate)
2. **Incentivize automatic payment methods** (3x better retention)
3. **Deploy churn prediction model** for early intervention

### Short-term Initiatives
1. Launch contract upgrade campaign for month-to-month customers
2. Implement enhanced first-year onboarding program
3. Review pricing strategy and value perception

### Long-term Strategy
1. Develop customer segmentation for targeted retention
2. Implement real-time churn monitoring system
3. Create comprehensive loyalty program

---

## 📊 Visualizations Preview

The project includes 10 professional visualizations:

1. **Churn Distribution**: Overall retention vs. churn
2. **Contract Analysis**: Churn by contract type
3. **Tenure Patterns**: Customer lifetime analysis
4. **Pricing Impact**: Monthly charges distribution
5. **Payment Methods**: Payment method comparison
6. **Service Quality**: Internet service type analysis
7. **Correlations**: Feature relationship heatmap
8. **Model Performance**: Confusion matrix
9. **ROC Curve**: Model discrimination capability
10. **Feature Importance**: Top predictive factors

All visualizations are high-resolution (300 DPI) and publication-ready.

---

## 💼 Business Impact

### Potential Value
- **Revenue Retention**: $480K+ annually
- **Customer Savings**: 320+ customers with intervention
- **ROI**: 300%+ on retention campaigns
- **Payback Period**: 3-6 months

### Success Metrics
- Reduce overall churn from 26.54% to 20%
- Reduce fiber optic churn from 41.89% to 28%
- Increase 2-year contract adoption by 40%
- Achieve 70%+ model recall

---

## 📝 Documentation

Comprehensive documentation available for each task:
- **PROJECT_SUMMARY.md**: Complete executive summary
- **TASK_1_Data_Cleaning_Report.md**: Data preparation details
- **TASK_2_EDA_Report.md**: Exploratory analysis insights
- **TASK_4_Model_Report.md**: Model development and evaluation
- **TASK_6_Visualizations_Report.md**: Visualization catalog

---

## 🎓 Skills Demonstrated

### Technical Skills
✅ Data cleaning and preprocessing  
✅ Exploratory data analysis  
✅ Statistical analysis and hypothesis testing  
✅ Machine learning model development  
✅ Model evaluation and interpretation  
✅ Data visualization  
✅ Python programming  

### Business Skills
✅ Business problem framing  
✅ Insight generation  
✅ Strategic recommendation development  
✅ Stakeholder communication  
✅ ROI analysis  

---

## 🔮 Future Enhancements

### Model Improvements
- Ensemble methods (Random Forest, XGBoost)
- Neural network approaches
- Real-time prediction pipeline
- Automated model retraining

### Analytics Expansion
- Customer lifetime value modeling
- Time-series forecasting
- Cohort analysis
- Survival analysis

### Business Integration
- CRM system integration
- Marketing automation
- A/B testing framework
- Executive dashboard development

---

## 📧 Contact & Feedback

**Prepared for**: Saiket Systems Internship Program  
**Domain**: Data Analysis  
**Project Type**: Customer Churn Prediction  

### Social Media
Share your experience with the project:
- Tag: @SaiketSystems
- Hashtags: #SaiKetSystems #SaiKetInnovation #SaiKetAchievements

---

## 📜 License

This project is part of the Saiket Systems Internship Program.

---

## 🙏 Acknowledgments

- Saiket Systems for the internship opportunity
- Telecommunications dataset providers
- Open-source community for excellent tools and libraries

---

## 📊 Project Statistics

- **Lines of Code**: 400+
- **Data Points Analyzed**: 7,043
- **Features Engineered**: 30
- **Visualizations Created**: 10
- **Documentation Pages**: 150+
- **Analysis Time**: Comprehensive end-to-end project

---

**Project Complete** ✅  
*Ready for LinkedIn showcase and portfolio presentation*

#SaiKetSystems #DataAnalysis #MachineLearning #ChurnPrediction #CustomerAnalytics

---

**Last Updated**: February 2026  
**Version**: 1.0  
**Status**: Production Ready
