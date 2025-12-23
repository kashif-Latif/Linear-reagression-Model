import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("linear_regression_dataset.csv")

X = df.drop("bill", axis=1)
y = df["bill"]

# Split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Train model
model = LinearRegression()
model.fit(X_train, y_train)

print("Linear Regression Model trained!")

# ----- USER INPUT -----
print("\nEnter household details:")
fans = int(input("Number of fans: "))
ac_hours = float(input("AC hours per day: "))
lights = int(input("Number of lights: "))
usage_hours = float(input("Total daily usage hours: "))
members = int(input("Number of family members: "))

sample = [[fans, ac_hours, lights, usage_hours, members]]

pred_bill = model.predict(sample)[0]

print(f"\nPredicted Monthly Bill: {pred_bill:.0f} PKR")

# ----- ADD MATPLOTLIB VISUALIZATION -----

# ---- 1) Scatter Plot: Actual vs Predicted ----
y_pred_test = model.predict(X_test)

plt.figure(figsize=(7,5))
plt.scatter(y_test, y_pred_test)
plt.xlabel("Actual Bills")
plt.ylabel("Predicted Bills")
plt.title("Actual vs Predicted Electricity Bills")
plt.grid(True)
plt.show()

# ---- 2) Bar Graph of User Input Prediction ----
plt.figure(figsize=(6,4))
plt.bar(["Predicted Bill"], [pred_bill])
plt.title("Predicted Monthly Electricity Bill")
plt.ylabel("Bill Amount (PKR)")
plt.show()


# ----- APPEND TO CSV -----
row = pd.DataFrame([{
    "fans": fans,
    "ac_hours": ac_hours,
    "lights": lights,
    "usage_hours": usage_hours,
    "members": members,
    "bill": pred_bill
}])

row.to_csv("linear_regression_dataset.csv", mode="a", header=False, index=False)

print("\nSaved to CSV successfully!")
