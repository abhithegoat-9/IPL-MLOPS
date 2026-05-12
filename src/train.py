import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import LabelEncoder
from sklearn.model_selection import train_test_split
import mlflow
import mlflow.sklearn

# Load dataset
df = pd.read_csv("data/ipl.csv")

# Initialize encoders
le_team = LabelEncoder()
le_venue = LabelEncoder()

# Fit encoder on ALL team-related columns
all_teams = pd.concat([df["team1"], df["team2"], df["toss_winner"], df["winner"]])
le_team.fit(all_teams)

# Transform team columns
df["team1"] = le_team.transform(df["team1"])
df["team2"] = le_team.transform(df["team2"])
df["toss_winner"] = le_team.transform(df["toss_winner"])
df["winner"] = le_team.transform(df["winner"])

# Encode venue
le_venue.fit(df["venue"])
df["venue"] = le_venue.transform(df["venue"])

# Split features and target
X = df.drop("winner", axis=1)
y = df["winner"]

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

# Start MLflow
mlflow.start_run()

# Train model
model = RandomForestClassifier()
model.fit(X_train, y_train)

# Evaluate
accuracy = model.score(X_test, y_test)

# Log to MLflow
mlflow.log_metric("accuracy", accuracy)
mlflow.sklearn.log_model(model, "model")

mlflow.end_run()

print("Accuracy:", accuracy)

import joblib
joblib.dump(model, "model.pkl")