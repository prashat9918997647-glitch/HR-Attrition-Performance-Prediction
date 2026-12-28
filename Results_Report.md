# HR Employee Attrition and Performance — Results
## Problem
The supplied brief requires two models: attrition classification and next-year performance regression. The models are combined to find high-risk, high-potential synthetic employees for support review.
## Dataset
5,566 raw rows, 27 columns; 66 duplicates and 47 invalid records removed, leaving 5,453. There were also formatting anomalies and missing values. Train-only preprocessing pipelines protect the held-out test set from fitted data transformations.
## Final results
Classifier: Balanced Logistic Regression; threshold 0.7.
Accuracy: 87.35%; precision: 66.67%; recall: 64.71%; F1: 0.657; ROC-AUC: 0.894. Complete target: met.
Regressor: Linear Regression; R²: 0.395; RMSE: 8.07; MAE: 6.39. Complete target: not met.
## Model comparison
### Classification (default threshold .5)
                     Accuracy  Precision  Recall      F1  ROC-AUC
Logistic Regression    0.8854     0.7516  0.5784  0.6537   0.8961
Random Forest          0.8799     0.7355  0.5588  0.6351   0.8937
Decision Tree          0.8662     0.6576  0.5931  0.6237   0.8611
Naive Bayes            0.8222     0.5281  0.4608  0.4921   0.8105
KNN                    0.7956     0.3208  0.0833  0.1323   0.5970
### Regression
                             R2    RMSE     MAE
Linear Regression        0.3951  8.0705  6.3943
Random Forest Regressor  0.3452  8.3970  6.6732
KNN Regressor            0.2227  9.1487  7.2678
Decision Tree Regressor  0.1401  9.6229  7.6771
## Insights and conclusion
Classifier permutation ranking: monthly_income, years_at_company, years_in_current_role, overtime, environment_satisfaction.
Random Forest regression importance ranking: job_satisfaction, training_hours_last_year, work_life_balance, environment_satisfaction, remote_work_ratio.
The combined held-out list flags 37 synthetic employees. Suggested action is voluntary discussion of workplace conditions and development-support needs. Model associations are not causal and must not determine employment, promotions or pay. The performance-score model does not reach the required R², so richer historical features and additional independent validation are needed.
