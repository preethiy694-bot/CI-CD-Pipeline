
from feature_extractor import get_staged_features
from predictor import predict_risk

print("\n===================================")
print("       PIPELINE GUARD AI")
print("===================================")

try:
    features = get_staged_features()

    if features["changed_files"] == 0:
        print("No staged changes found.")
        print("Nothing to analyse.")
    else:
        risk, probability, reasons = predict_risk(features)

        print("\nCode Changes Analysed:")
        print("Files Changed:", features["changed_files"])
        print("Lines Added:", features["lines_added"])
        print("Lines Deleted:", features["lines_deleted"])

        print("\nAI PREDICTION:", risk, "RISK")
        print("Model Probability:", round(probability, 2), "%")

        print("\nRisk Explanation:")
        for reason in reasons:
            print("-", reason)

        print("\nPlease review your code before committing.")

except Exception as e:
    print("Prediction could not be completed:", e)

print("\nPipeline Guard AI check finished.")
print("Commit is allowed in warning-only mode.")
exit(0)
