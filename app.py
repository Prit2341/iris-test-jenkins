from flask import Flask, render_template, jsonify
from sklearn.datasets import load_iris
import pandas as pd

app = Flask(__name__)

def get_iris_data():
    iris = load_iris()
    df = pd.DataFrame(iris.data, columns=iris.feature_names)
    df['target'] = iris.target
    df['species'] = df['target'].map({0: 'setosa', 1: 'versicolor', 2: 'virginica'})
    return df

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/data')
def data():
    df = get_iris_data()
    return jsonify(df.to_dict(orient='records'))

@app.route('/api/summary')
def summary():
    df = get_iris_data()
    summary = df.groupby('species').mean(numeric_only=True).round(2).to_dict()
    return jsonify(summary)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
