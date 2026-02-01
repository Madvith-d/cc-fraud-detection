import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report
from imblearn.over_sampling import SMOTE
import joblib
# Load the dataset
df = pd.read_csv('./data/creditcard.csv')

# Display basic information
#print(df.info())
#print(df.describe())

df_cols = df.drop(columns=['Class'])
print(df_cols.head())
x_train , x_test , y_train , y_test = train_test_split(df_cols, df['Class'], test_size=0.2, random_state=42)
x_train.to_csv("x_train.csv", index=False)
x_test.to_csv("x_test.csv", index=False)
y_train.to_csv("y_train.csv", index=False)
y_test.to_csv("y_test.csv", index=False)
print(x_train.shape)
print(x_test.shape)
print(y_train.shape)
print(y_test.shape)
smote = SMOTE(random_state=42)
x_train_smote, y_train_smote = smote.fit_resample(x_train, y_train)


log_reg = LogisticRegression(random_state=42)
log_reg.fit(x_train_smote, y_train_smote)

y_pred = log_reg.predict(x_test)

print("Accuracy:", accuracy_score(y_test, y_pred))
print("Confusion Matrix:", confusion_matrix(y_test, y_pred))
print("Classification Report:", classification_report(y_test, y_pred))


modeldata = {
    'model': log_reg,
    'features': x_train.columns.tolist(),
    'target': 'Class'
}
joblib.dump(modeldata, 'model/fraud_model.pkl')