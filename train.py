import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import LabelEncoder
import pickle

# Data load karo
df = pd.read_csv('iris.csv')

# Agar 'Id' column hai to use hata do (Yehi error ki wajah thi)
if 'Id' in df.columns:
    df = df.drop(columns=['Id'])

# Species ko numbers me badlo
le = LabelEncoder()
df['Species'] = le.fit_transform(df['Species'])

# Input (X) aur Output (y) alag karo
X = df.drop(columns=['Species'])
y = df['Species']

# Train karo
x_train, x_test, y_train, y_test = train_test_split(X, y, test_size=0.2)
model = LogisticRegression(max_iter=1000)
model.fit(x_train, y_train)

# Save karo
with open('iris_model.pkl', 'wb') as f:
    pickle.dump(model, f)

print("Model naye tarike se save ho gaya!")