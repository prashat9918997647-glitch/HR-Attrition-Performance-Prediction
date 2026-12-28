# HR Attrition and Performance Prediction

## Objective
Predict whether an employee may leave the organisation (classification) and estimate their next-year performance score (regression). Compare six machine-learning algorithm families on the original synthetic data provided with the project brief.

## Files
- HR_Attrition_Performance.ipynb — worked notebook with the 102 questions, code, actual outputs and visualisations.
- hr_attrition_performance.csv — original dataset (do not change the raw CSV).
- hr_Project_Brief.docx — original assignment brief.
- hr_ML_Project_QUESTIONS.ipynb — original unanswered template for practice.
- hr_preprocessing.py — small helper that learns the IQR limits on training data.
- requirements.txt — Python libraries.
- models/ — fitted pipelines and decision threshold.
- classification_results.csv, regression_results.csv — comparison tables.
- employee_risk_review.csv — predictions for the same held-out employee group, for the synthetic exercise only.
- results_summary.json — measured final results.
- Viva_Notes.txt — explanation and questions for practising the presentation.

## How to run in VS Code (Windows)
1. Extract the ZIP. Open the extracted HR_Capstone folder in VS Code.
2. Select a Python interpreter (Python 3.11 or 3.12 recommended).
3. In the VS Code terminal run:
   ```powershell
   python -m pip install -r requirements.txt
   ```
4. Open HR_Attrition_Performance.ipynb, select the Python kernel, and click Run All.
5. Wait for the grid search, cross-validation and learning curves. These can take several minutes. All plots and comparison tables appear below the relevant cells.
6. If you prefer browser-based Jupyter, run `python -m jupyter notebook` from this folder.

## What to explain
The data is deliberately dirty. First audit it, then clean its formats, remove duplicates and invalid records, explore patterns, engineer features, create train/test splits, and train/evaluate models. The full-data cleaned dataframe is for exploratory analysis. Separate pipelines fit imputation, IQR caps, encoding and scaling on training rows only. Both targets, employee IDs, age and gender are excluded from model predictors. Age and gender remain available for descriptive analysis; they should not be used to automate employment decisions.

Classification uses accuracy, precision, recall, F1 and ROC-AUC. Regression uses R², RMSE and MAE. Tune random forests using cross-validation. Choose the classifier threshold with a validation set, not a test set. Not every target in the brief must be achieved; report the measured gap rather than changing the data or scores.

The models are a teaching demonstration built on synthetic data. They are not validated for real workplace decisions. Review, modify and understand the notebook before presenting, and follow your course's rules for crediting assistance.
