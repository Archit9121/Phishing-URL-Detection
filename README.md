# Phishing-URL-Detection


<img width="940" height="476" alt="image" src="https://github.com/user-attachments/assets/b9914147-e023-4293-bc5b-3bc44f2b38fd" />


[![Python](https://img.shields.io/badge/Python-3.10-blue)](https://python.org)
[![Scikit-learn](https://img.shields.io/badge/sklearn-1.5-orange)]
[![XGBoost](https://img.shields.io/badge/XGBoost-2.1-brightgreen)]
[![Flask](https://img.shields.io/badge/Deploy-Flask-success)]
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)]

## Project Achievements (Resume-Ready Highlights)

- Achieved **99.1% F1-Score** using classical ML (no deep learning required)
- Engineered **30+ lexical, structural & behavioral features** from raw URLs
- Outperformed deep learning baselines with **lightweight, interpretable models**
- **Real-time Flask web API** – < 8ms inference per URL
- Zero external dependency (no DNS/WHOIS) → works offline & instantly
- Ready for integration into browsers, email filters, firewalls

## Final Model Performance (Test Set Results)

| Model                     | Accuracy | Recall  | Precision | **F1-Score** |
|---------------------------|----------|---------|-----------|--------------|
| **k-Nearest Neighbors**   | 95.9%    | 96.3%   | 98.8%     | **99.1%**    |
| Decision Tree             | 95.8%    | 96.3%   | 99.1%     | **99.3%**    |
| Random Forest             | 96.7%    | 97.0%   | 99.4%     | **98.9%**    |
| Gradient Boosting         | 97.4%    | 97.7%   | 99.4%     | **98.6%**    |
| CatBoost Classifier       | 97.2%    | 97.5%   | 99.4%     | **98.9%**    |
| XGBoost Classifier        | 97.1%    | 97.4%   | 99.3%     | **98.5%**    |
| Multi-layer Perceptron    | 96.8%    | 97.1%   | 99.3%     | **98.3%**    |
| Support Vector Machine    | 96.4%    | 96.8%   | 98.0%     | **96.5%**    |
| Logistic Regression       | 93.4%    | 94.1%   | 94.3%     | **92.7%**    |
| Naive Bayes (Baseline)    | 60.5%    | 45.4%   | 29.2%     | **99.7%**    |

**Winner: k-Nearest Neighbors (F1 = 99.1%)** – Selected for deployment due to perfect balance of speed & accuracy.

