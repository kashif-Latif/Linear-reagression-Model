⚡ Electricity Bill Prediction using Linear Regression

Predict your monthly electricity bill (PKR) using Linear Regression and visualize results with Matplotlib.
This project takes real household inputs, predicts electricity cost, plots performance graphs, and automatically grows the dataset over time.

🚀 Project Highlights

📈 Linear Regression model for bill prediction

🧮 Takes real-time user input

📊 Visualizes results using Matplotlib

🧠 Compares Actual vs Predicted bills

💾 Automatically appends new data to CSV

⚙️ Beginner-friendly & well-structured

🏠 Input Features

The prediction is based on the following household parameters:

Feature	Description
Fans	Number of fans
AC Hours	AC usage hours per day
Lights	Number of lights
Usage Hours	Total daily electricity usage
Members	Number of family members

📂 Project Structure
📦 electricity-bill-prediction
 ┣ 📄 linear_regression_dataset.csv
 ┣ 📄 linear_regression_bill_predictor.py
 ┣ 📄 README.md

🛠️ Tech Stack

🐍 Python

📦 Pandas

📈 Matplotlib

🤖 Scikit-learn (Linear Regression)


▶️ How to Run

1️⃣ Clone the repository

git clone https://github.com/your-username/electricity-bill-prediction.git


2️⃣ Navigate to project directory

cd electricity-bill-prediction


3️⃣ Run the script

python linear_regression_bill_predictor.py

🖥️ Sample Output
Linear Regression Model trained!

Enter household details:
Number of fans: 3
AC hours per day: 6
Number of lights: 8
Total daily usage hours: 10
Number of family members: 4

Predicted Monthly Bill: 14500 PKR
Saved to CSV successfully!

📊 Visualizations Included
🔹 Actual vs Predicted Scatter Plot

Shows how closely the model predictions match real values

Helps evaluate model performance visually

🔹 Predicted Bill Bar Graph

Displays the user’s predicted monthly bill

Simple and clean representation

🔄 Dataset Auto-Update

After every prediction:

New user input + predicted bill is appended to
linear_regression_dataset.csv

Enables continuous learning & dataset growth