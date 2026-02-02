import pandas as pd
from sklearn.linear_model import LogisticRegression

# Load dataset
data = pd.read_csv("loan_data.csv")

# Convert output to numbers
data["Loan_Status"] = data["Loan_Status"].map({"Y": 1, "N": 0})

# Inputs and output
X = data[["ApplicantIncome", "LoanAmount", "Credit_History"]]
y = data["Loan_Status"]

# Train model
model = LogisticRegression()
model.fit(X, y)

# New applicant data
new_applicant = [[3000, 180, 0]]

prediction = model.predict(new_applicant)

print("Prediction Result:")
if prediction[0] == 1:
    print("✅ Loan Approved")
else:
    print("❌ Loan Rejected")

# Reason interpretation
income, loan, credit = new_applicant[0]
print("Reason:")
if credit == 0:
    print("- Poor credit history")
elif loan > income:
    print("- Loan amount too high compared to income")
else:
    print("- Meets eligibility criteria")