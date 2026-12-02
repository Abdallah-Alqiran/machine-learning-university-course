"""
Confusion Matrix Case Study - Machine Learning Assignment
==========================================================
Problem Statement:
A machine learning model is designed to predict whether a patient has a disease.
The model was tested on 100 patients with the following confusion matrix results:

Actual / Predicted   Positive   Negative
Positive                40         10
Negative                 5         45

Tasks:
1. Identify TP, TN, FP, FN, Correct and Incorrect predictions.
2. Calculate evaluation metrics: Accuracy, Precision, Recall, and F1-Score.
"""

# ==========================================
# Section 1: Confusion Matrix Definition
# ==========================================
# Original values from the assignment table:
# Actual Positive row:
TP = 40  # True Positive: Actual Positive & Predicted Positive
FN = 10  # False Negative: Actual Positive & Predicted Negative

# Actual Negative row:
FP = 5   # False Positive: Actual Negative & Predicted Positive
TN = 45  # True Negative: Actual Negative & Predicted Negative

TOTAL_EXPECTED_PATIENTS = 100


# ==========================================
# Section 2: Validation & Counts
# ==========================================
total_patients = TP + TN + FP + FN

# Validation: ensure counts match expected total
if total_patients != TOTAL_EXPECTED_PATIENTS:
    raise ValueError(
        f"Validation Error: Total patients ({total_patients}) does not match expected ({TOTAL_EXPECTED_PATIENTS})."
    )

# Correct and Incorrect predictions
correct_predictions = TP + TN
incorrect_predictions = FP + FN

# Sanity check: correct + incorrect must equal total
assert correct_predictions + incorrect_predictions == total_patients, "Total check failed!"


# ==========================================
# Section 3: Metric Calculation Helper
# ==========================================
def safe_divide(numerator: float, denominator: float) -> float:
    """
    Safely divides two numbers, handling division by zero appropriately.
    Returns 0.0 if the denominator is 0.
    """
    return (numerator / denominator) if denominator != 0 else 0.0


# ==========================================
# Section 4: Evaluation Metrics
# ==========================================
# 1. Accuracy: Overall proportion of correct predictions among all patients
accuracy = safe_divide(TP + TN, total_patients)

# 2. Precision: Out of all patients predicted Positive, how many actually have the disease?
precision = safe_divide(TP, TP + FP)

# 3. Recall (Sensitivity): Out of all patients who actually have the disease, how many did we detect?
recall = safe_divide(TP, TP + FN)

# 4. F1-Score: Harmonic mean of Precision and Recall
f1_score = safe_divide(2 * precision * recall, precision + recall)


# ==========================================
# Section 5: Formatted Output Display
# ==========================================
def display_results():
    print("=" * 60)
    print("      MACHINE LEARNING - CONFUSION MATRIX CASE STUDY        ")
    print("=" * 60)

    # Section 1: Confusion Matrix Table
    print("\n[SECTION 1] Original Confusion Matrix")
    print("-" * 50)
    print(f"{'Actual / Predicted':<20} | {'Predicted Positive':<18} | {'Predicted Negative':<18}")
    print("-" * 50)
    print(f"{'Actual Positive':<20} | {TP:<18} | {FN:<18}")
    print(f"{'Actual Negative':<20} | {FP:<18} | {TN:<18}")
    print("-" * 50)

    # Section 2: Components
    print("\n[SECTION 2] Confusion Matrix Components")
    print("-" * 50)
    print(f"  • True Positive  (TP) : {TP:>3}  (Sick patient correctly identified as Sick)")
    print(f"  • True Negative  (TN) : {TN:>3}  (Healthy patient correctly identified as Healthy)")
    print(f"  • False Positive (FP) : {FP:>3}  (Healthy patient incorrectly flagged as Sick - Type I Error)")
    print(f"  • False Negative (FN) : {FN:>3}  (Sick patient incorrectly missed as Healthy - Type II Error)")

    # Section 3: Summary of Predictions
    print("\n[SECTION 3] Prediction Results Summary")
    print("-" * 50)
    print(f"  • Total Patients Tested    : {total_patients:>3}")
    print(f"  • Total Correct (TP + TN)  : {correct_predictions:>3} ({safe_divide(correct_predictions, total_patients) * 100:.2f}%)")
    print(f"  • Total Incorrect (FP + FN): {incorrect_predictions:>3} ({safe_divide(incorrect_predictions, total_patients) * 100:.2f}%)")

    # Section 4: Evaluation Metrics
    print("\n[SECTION 4] Evaluation Metrics")
    print("-" * 50)
    print(f"  • Accuracy            : {accuracy * 100:6.2f}%  ({TP + TN}/{total_patients})")
    print(f"  • Precision           : {precision * 100:6.2f}%  ({TP}/{TP + FP})")
    print(f"  • Recall (Sensitivity): {recall * 100:6.2f}%  ({TP}/{TP + FN})")
    print(f"  • F1-Score            : {f1_score * 100:6.2f}%  (2 * P * R / (P + R))")
    print("=" * 60)


if __name__ == "__main__":
    display_results()
