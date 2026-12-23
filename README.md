# 🌸 Iris Flower Classification

A supervised Machine Learning classification project built using Python, Pandas, and scikit-learn to classify iris flower species into three categories (*Setosa*, *Versicolor*, and *Virginica*) based on sepal and petal measurements.

## 📁 Repository Structure

- **`iris.csv`** — Dataset containing 150 flower samples with 4 morphological features (`sepal_length`, `sepal_width`, `petal_length`, `petal_width`) and target species.
- **`train.py`** — Script for data loading, preprocessing, model training, evaluation, and serializing the trained classifier.
- **`iris_model.pkl`** — Saved/serialized machine learning model ready for inference.
- **`app.py`** — Prediction script/application that loads `iris_model.pkl` to predict the flower species for new input measurements.
- **`requirements.txt`** — List of Python libraries required to run the project.

## 🛠️ Tech Stack

- **Language:** Python
- **Data Manipulation:** Pandas, NumPy
- **Machine Learning:** scikit-learn

## ⚙️ How to Run Locally

1. **Clone the repository:**
   ```bash
   git clone https://github.com
   cd Iris-Flower-Classification
   ```

2. **Install the required dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Train the model (optional, as `iris_model.pkl` is already included):**
   ```bash
   python train.py
   ```

4. **Run the prediction script:**
   ```bash
   python app.py
   ```

## 👤 Author

**Yash Mudgal**  
- GitHub: [@yashmudgalsharmatech](https://github.com)  
- LinkedIn: [Yash Mudgal](https://linkedin.com)
