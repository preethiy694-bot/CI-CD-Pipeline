# 🚀 Pipeline Guard AI
### AI-Based Pre-Commit CI/CD Failure Prediction System

## 📌 Project Overview

Pipeline Guard AI is an AI-assisted code risk prediction system designed to identify potentially risky code changes before they are committed to a Git repository.

Traditionally, developers discover errors during later stages of the CI/CD pipeline, such as building and testing. Pipeline Guard AI introduces an early checking mechanism using a Git pre-commit hook and a Machine Learning model.

It analyses code change information, predicts the risk level, and displays a warning before allowing the commit to proceed.

## 🎯 Problem Statement

In traditional software development workflows, code issues are often identified only after changes have been committed and submitted to the CI/CD pipeline. This can lead to build failures, debugging effort, and wasted development time.

## 💡 Proposed Solution

Pipeline Guard AI provides an early risk assessment before a Git commit.

It combines:
- Git pre-commit hooks
- Code change analysis
- Machine Learning-based risk prediction
- Risk score and warning messages

## ⚙️ How It Works

1. A developer modifies source code.
2. The developer stages the changes using `git add`.
3. The developer attempts to commit using `git commit`.
4. The Git pre-commit hook automatically executes Pipeline Guard AI.
5. The system analyses the code changes.
6. The ML model predicts the risk probability.
7. A risk level and explanation are displayed.
8. In warning-only mode, the commit is allowed to continue even when a warning is generated.

## 🧠 Key Features

- **Pre-Commit Analysis:** Checks code changes before a Git commit.
- **AI-Based Risk Prediction:** Uses a trained Machine Learning model to estimate risk.
- **Risk Classification:** Displays risk levels such as Low, Medium, or High.
- **Risk Probability:** Provides a numerical risk score.
- **Warning System:** Alerts developers about potentially risky changes.
- **Git Hook Integration:** Automatically triggers the analysis during the commit process.

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core implementation |
| Machine Learning | Risk prediction |
| Git | Version control |
| Git Hooks | Pre-commit automation |
| Joblib | Model serialization |
| VS Code | Development environment |
| GitHub | Source code hosting |

## 📊 Sample Output

```text
===================================
       PIPELINE GUARD AI
===================================

Code Changes Analysed:
Files Changed: 5
Lines Added: 50
Lines Deleted: 23

AI PREDICTION: MEDIUM RISK
Model Probability: 62.67 %

Risk Explanation:
- No individual high-risk change indicators detected
- The demo ML model assigned a moderate risk score

Please review your code before committing.

Pipeline Guard AI check finished.
Commit is allowed in warning-only mode.
```

## 🌟 Project Uniqueness

Unlike workflows that identify problems only after code reaches the CI/CD pipeline, Pipeline Guard AI attempts to assess code-change risk at the pre-commit stage.

This provides developers with an early warning and an opportunity to review potentially risky changes before committing.

## 🔮 Future Enhancements

- Train the model using larger real-world CI/CD failure datasets.
- Integrate with automated build and testing pipelines.
- Improve prediction accuracy using additional code metrics.
- Provide detailed explanations for individual risk indicators.
- Support configurable warning and blocking modes.

## 👩‍💻 Developed As

An AI and Machine Learning-based project demonstrating early-stage code risk assessment through Git pre-commit automation.