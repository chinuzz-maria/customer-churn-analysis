# TASK 2: EXPLORATORY DATA ANALYSIS (EDA)
## Saiket Systems - Customer Churn Analysis Project

---

## Overview
This document presents comprehensive exploratory data analysis of the telecommunications customer churn dataset, revealing critical patterns and insights that drive customer attrition.

---

## 1. Overall Churn Analysis

### Churn Rate
- **Overall Churn Rate**: 26.54%
- **Churned Customers**: 1,869
- **Retained Customers**: 5,174
- **Total Customers**: 7,043

**Key Finding**: More than 1 in 4 customers have churned, indicating a significant retention challenge.

---

## 2. Customer Demographics Analysis

### 2.1 Gender Distribution
| Gender | Count | Percentage |
|--------|-------|------------|
| Male   | 3,555 | 50.48%     |
| Female | 3,488 | 49.52%     |

**Insight**: Nearly perfect gender balance in customer base.

### 2.2 Senior Citizen Status
| Status | Count | Percentage |
|--------|-------|------------|
| No     | 5,901 | 83.79%     |
| Yes    | 1,142 | 16.21%     |

**Insight**: Senior citizens represent a smaller segment of the customer base.

### 2.3 Partner Status
| Status | Count | Percentage |
|--------|-------|------------|
| No     | 3,641 | 51.70%     |
| Yes    | 3,402 | 48.30%     |

**Insight**: Customers are fairly evenly split between having partners and not.

### 2.4 Dependents
| Status | Count | Percentage |
|--------|-------|------------|
| No     | 4,933 | 70.04%     |
| Yes    | 2,110 | 29.96%     |

**Insight**: Majority of customers do not have dependents.

---

## 3. Tenure Analysis

### Statistical Summary
- **Mean Tenure**: 32.37 months
- **Median Tenure**: 29.00 months
- **Minimum Tenure**: 0 months
- **Maximum Tenure**: 72 months

### Distribution Characteristics
- Right-skewed distribution
- Significant concentration of customers in the 1-12 month range
- Clear pattern: newer customers are at higher risk of churning

**Critical Insight**: The first year is crucial for customer retention.

---

## 4. Contract Type Analysis

### Churn Rates by Contract Type

| Contract Type   | Total Customers | Churned | Churn Rate |
|----------------|-----------------|---------|------------|
| Month-to-month | 3,875           | 1,655   | **42.71%** |
| One year       | 1,473           | 166     | 11.27%     |
| Two year       | 1,695           | 48      | **2.83%**  |

### Key Findings:
1. **Month-to-month contracts** have an alarmingly high churn rate of 42.71%
2. **Two-year contracts** show excellent retention with only 2.83% churn
3. Contract commitment length is **inversely correlated** with churn
4. **Strategic Priority**: Convert month-to-month customers to longer contracts

---

## 5. Payment Method Analysis

### Churn Rates by Payment Method

| Payment Method              | Total | Churned | Churn Rate |
|----------------------------|-------|---------|------------|
| Electronic check           | 2,365 | 1,071   | **45.29%** |
| Mailed check              | 1,612 | 308     | 19.11%     |
| Bank transfer (automatic)  | 1,544 | 258     | 16.71%     |
| Credit card (automatic)    | 1,522 | 232     | 15.24%     |

### Critical Insights:
1. **Electronic check** users have the **highest churn rate** at 45.29%
2. **Automatic payment methods** show significantly better retention
3. Electronic check may indicate:
   - Less commitment to service
   - Manual payment friction
   - Financial instability concerns

**Recommendation**: Incentivize switch to automatic payment methods

---

## 6. Internet Service Analysis

### Churn Rates by Internet Service Type

| Service Type | Total Customers | Churned | Churn Rate |
|-------------|-----------------|---------|------------|
| Fiber optic | 3,096           | 1,297   | **41.89%** |
| DSL         | 2,421           | 459     | 18.96%     |
| No Internet | 1,526           | 113     | 7.40%      |

### Alarming Discovery:
1. **Fiber optic** customers churn at **41.89%** - more than double DSL customers
2. Despite being the premium service, fiber optic has the worst retention
3. Possible causes:
   - Service quality issues
   - Price sensitivity
   - Competitive pressure
   - Unmet expectations

**Urgent Action Required**: Investigate fiber optic service quality and customer satisfaction

---

## 7. Monthly Charges Analysis

### Price Point Comparison

| Customer Segment | Average Monthly Charges |
|-----------------|-------------------------|
| All Customers   | $64.76                  |
| Churned        | **$74.44**              |
| Retained       | $61.27                  |

### Insights:
- Churned customers paid **$13.17 more per month** on average
- Higher charges correlate with increased churn risk
- Price sensitivity is a significant factor
- May indicate **value perception issues**

---

## 8. Key Patterns and Relationships

### High-Risk Customer Profile:
✗ Month-to-month contract
✗ Electronic check payment
✗ Fiber optic internet
✗ Short tenure (< 12 months)
✗ High monthly charges (> $70)
✗ No dependents
✗ Paperless billing

### Low-Risk Customer Profile:
✓ Two-year contract
✓ Automatic payment method
✓ Longer tenure (> 24 months)
✓ Moderate monthly charges
✓ Has dependents
✓ Additional services bundled

---

## 9. Data Distribution Insights

### Tenure Distribution:
- **Peak churn risk**: Months 1-12
- **Stabilization**: After 24 months
- **Loyal customers**: 60+ months show minimal churn

### Service Adoption:
- High adoption of streaming services among churned customers
- Suggests services alone don't prevent churn
- Value proposition may not match price point

---

## 10. Correlation Findings

**Positive Correlations with Churn**:
1. Higher monthly charges (+)
2. Fiber optic service (+)
3. Electronic check payment (+)
4. Month-to-month contract (+)
5. Paperless billing (+)

**Negative Correlations with Churn**:
1. Longer tenure (-)
2. Two-year contract (-)
3. Automatic payments (-)
4. Having dependents (-)
5. Having partner (-)

---

## 11. Business Insights

### Critical Success Factors for Retention:
1. **Contract Length**: Strongest predictor of retention
2. **Payment Method**: Automatic > Manual
3. **Service Quality**: Fiber optic needs immediate attention
4. **Early Engagement**: First year is make-or-break
5. **Pricing Strategy**: Value perception issues at higher price points

### Market Segmentation Opportunities:
- **Loyal Core**: Long-tenure, contracted, family customers
- **At-Risk Premium**: High-paying, month-to-month, fiber optic users
- **New Customers**: First-year subscribers needing engagement
- **Price-Sensitive**: Electronic check users seeking value

---

## 12. Statistical Validation

All findings based on:
- **Sample Size**: 7,043 customers
- **Statistical Significance**: Differences are substantial and actionable
- **Data Quality**: Cleaned and validated dataset
- **Reliability**: Patterns consistent across multiple variables

---

## 13. Recommendations Based on EDA

### Immediate Actions:
1. **Fiber Optic Review**: Investigate service quality issues
2. **Payment Method Incentives**: Drive automatic payment adoption
3. **Contract Upgrades**: Special offers for month-to-month customers
4. **New Customer Onboarding**: Enhanced first-year experience
5. **Pricing Review**: Address value perception at higher price points

### Strategic Initiatives:
1. Develop targeted retention programs by customer segment
2. Create early warning system for at-risk customers
3. Implement proactive engagement in months 1-12
4. Review fiber optic infrastructure and support
5. Bundle services for better value perception

---

## Conclusion

The EDA reveals clear, actionable patterns in customer churn:
- **Contract type** is the strongest differentiator
- **Fiber optic service** has critical retention issues
- **Payment method** strongly correlates with loyalty
- **First year** is the most vulnerable period
- **Price sensitivity** affects high-charge customers

These insights provide a solid foundation for predictive modeling and retention strategy development.

---

**Prepared for**: Saiket Systems Internship Program
**Task Completed**: Task 2 - Exploratory Data Analysis
**Status**: ✓ Complete

#SaiKetSystems #EDA #DataAnalysis #CustomerInsights #ChurnAnalysis
