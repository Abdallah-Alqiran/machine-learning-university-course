# Confusion Matrix Case Study - Machine Learning Lab

This repository contains the solution and comprehensive educational guide for the Machine Learning university case study on **Confusion Matrix** and **Classification Evaluation Metrics**.

---

## 1. Problem Statement

A binary classification model was evaluated on $100$ patients to predict whether a patient has a disease (**Positive**) or is healthy (**Negative**).

The test results are summarized in the following table:

| Actual / Predicted | Predicted Positive | Predicted Negative |
| :--- | :---: | :---: |
| **Actual Positive** | **40** | **10** |
| **Actual Negative** | **5** | **45** |

---

## 2. Mathematical Answers & Calculations

### Question 1 – Confusion Matrix Components
1. **True Positive (TP) = 40**  
   Patients who actually have the disease and the model correctly predicted Positive.
2. **True Negative (TN) = 45**  
   Patients who are healthy and the model correctly predicted Negative.
3. **False Positive (FP) = 5**  
   Patients who are healthy, but the model falsely predicted Positive (Type I Error / False Alarm).
4. **False Negative (FN) = 10**  
   Patients who actually have the disease, but the model falsely predicted Negative (Type II Error / Missed Case).
5. **Total Correct Predictions:**  
   $$\text{Correct} = \text{TP} + \text{TN} = 40 + 45 = 85$$
6. **Total Incorrect Predictions:**  
   $$\text{Incorrect} = \text{FP} + \text{FN} = 5 + 10 = 15$$

*Validation Check:* $85 + 15 = 100$ total patients.

---

### Question 2 – Evaluation Metrics

#### 1. Accuracy
Measures the overall percentage of correct predictions out of all patients.
$$\text{Accuracy} = \frac{\text{TP} + \text{TN}}{\text{TP} + \text{TN} + \text{FP} + \text{FN}} = \frac{40 + 45}{100} = \frac{85}{100} = 0.85 = 85.00\%$$

#### 2. Precision
Measures out of all patients the model classified as sick (Positive), how many truly have the disease.
$$\text{Precision} = \frac{\text{TP}}{\text{TP} + \text{FP}} = \frac{40}{40 + 5} = \frac{40}{45} \approx 0.8889 = 88.89\%$$

#### 3. Recall (Sensitivity)
Measures out of all patients who actually have the disease, how many the model successfully caught.
$$\text{Recall} = \frac{\text{TP}}{\text{TP} + \text{FN}} = \frac{40}{40 + 10} = \frac{40}{50} = 0.80 = 80.00\%$$

#### 4. F1-Score
The harmonic mean of Precision and Recall, balancing false positives and false negatives.
$$\text{F1-Score} = 2 \times \frac{\text{Precision} \times \text{Recall}}{\text{Precision} + \text{Recall}} = 2 \times \frac{\frac{40}{45} \times \frac{40}{50}}{\frac{40}{45} + \frac{40}{50}} = 2 \times \frac{0.88889 \times 0.80000}{0.88889 + 0.80000} \approx 84.21\%$$
Or directly using raw numbers:
$$\text{F1-Score} = \frac{2 \times \text{TP}}{2 \times \text{TP} + \text{FP} + \text{FN}} = \frac{2 \times 40}{2 \times 40 + 5 + 10} = \frac{80}{95} \approx 0.8421 = 84.21\%$$

---

## 3. How to Run the Python Script

Execute the standalone Python script using Python 3:

```bash
python3 confusion_matrix_case_study.py
```

### Expected Output
```text
============================================================
      MACHINE LEARNING - CONFUSION MATRIX CASE STUDY        
============================================================

[SECTION 1] Original Confusion Matrix
--------------------------------------------------
Actual / Predicted   | Predicted Positive | Predicted Negative
--------------------------------------------------
Actual Positive      | 40                 | 10                
Actual Negative      | 5                  | 45                
--------------------------------------------------

[SECTION 2] Confusion Matrix Components
--------------------------------------------------
  • True Positive  (TP) :  40  (Sick patient correctly identified as Sick)
  • True Negative  (TN) :  45  (Healthy patient correctly identified as Healthy)
  • False Positive (FP) :   5  (Healthy patient incorrectly flagged as Sick - Type I Error)
  • False Negative (FN) :  10  (Sick patient incorrectly missed as Healthy - Type II Error)

[SECTION 3] Prediction Results Summary
--------------------------------------------------
  • Total Patients Tested    : 100
  • Total Correct (TP + TN)  :  85 (85.00%)
  • Total Incorrect (FP + FN):  15 (15.00%)

[SECTION 4] Evaluation Metrics
--------------------------------------------------
  • Accuracy            :  85.00%  (85/100)
  • Precision           :  88.89%  (40/45)
  • Recall (Sensitivity):  80.00%  (40/50)
  • F1-Score            :  84.21%  (2 * P * R / (P + R))
============================================================
```

---

## 4. Key Takeaways: Precision vs. Recall in Healthcare

- **Why is Recall crucial in medicine?**
  A **False Negative** means a patient who actually has a disease is told they are healthy and sent home without treatment. Their condition could worsen or become fatal. Therefore, high Recall is prioritized to catch every sick patient.
- **What does Precision represent?**
  A **False Positive** means a healthy person is subjected to anxiety or further invasive confirmation tests (e.g., biopsy). High precision ensures that when a diagnosis is Positive, it is very trustworthy.
- **F1-Score:**
  Balances both metrics when there is an uneven class distribution or when both types of errors carry significant costs.
