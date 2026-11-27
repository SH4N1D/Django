"""Small reproducible demo classifier. Replace with a model trained on consented data."""
from functools import lru_cache

import numpy as np
from sklearn.compose import ColumnTransformer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, roc_auc_score

NUMERIC = [0, 1, 2]
CATEGORICAL = [3, 4, 5]
FEATURES = ('tenure', 'monthly_charges', 'support_tickets', 'contract', 'internet_service', 'payment_method')
FEATURE_GUIDE = {
    'tenure': ('Customer tenure', 'Months the customer has been with the service.', 'A longer relationship generally lowers the demo model’s churn estimate.'),
    'monthly_charges': ('Monthly bill', 'The recurring monthly charge in dollars.', 'Higher charges generally raise the demo model’s churn estimate.'),
    'support_tickets': ('Support requests', 'Support requests recorded in the last three months.', 'More requests generally raise the demo model’s churn estimate.'),
    'contract': ('Contract type', 'Month-to-month, one-year, or two-year agreement.', 'Longer commitments generally lower the demo model’s churn estimate.'),
    'internet_service': ('Internet service', 'Fiber optic, DSL, or no internet service.', 'The generated examples associate service type with different risk levels.'),
    'payment_method': ('Payment method', 'Electronic check, automatic payment, or mailed check.', 'The generated examples associate payment method with different risk levels.'),
}


def make_dataset(n=5000, seed=42):
    """Generate reproducible teaching data; this is not real customer evidence."""
    rng = np.random.default_rng(seed)
    rows = []
    for _ in range(n):
        tenure = int(rng.integers(0, 73))
        charges = float(rng.uniform(20, 125))
        tickets = int(rng.poisson(1.5))
        contract = rng.choice(['month-to-month', 'one-year', 'two-year'], p=[.56, .27, .17])
        internet = rng.choice(['fiber', 'dsl', 'none'], p=[.48, .37, .15])
        payment = rng.choice(['electronic', 'automatic', 'mailed'], p=[.42, .40, .18])
        risk = (1.45 - tenure * .032 + (contract == 'month-to-month') * 1.05
                - (contract == 'two-year') * .75 + (internet == 'fiber') * .20
                + (payment == 'electronic') * .38 + (payment == 'automatic') * -.28
                + tickets * .32 + (charges - 65) * .012)
        probability = 1 / (1 + np.exp(-risk))
        churned = rng.binomial(1, probability)
        rows.append((tenure, charges, tickets, contract, internet, payment, churned))
    return np.array(rows, dtype=object)


def make_pipeline():
    prep = ColumnTransformer([
        ('numbers', StandardScaler(), NUMERIC),
        ('categories', OneHotEncoder(handle_unknown='ignore'), CATEGORICAL),
    ])
    return Pipeline([('features', prep), ('classifier', LogisticRegression(max_iter=1000))])


@lru_cache(maxsize=1)
def get_model():
    data = make_dataset()
    model = make_pipeline()
    model.fit(data[:, :6], data[:, 6].astype(int))
    return model


def assess(values):
    row = [[values[k] for k in FEATURES]]
    probability = float(get_model().predict_proba(row)[0][1])
    return probability, 'At risk' if probability >= .5 else 'Likely to stay'


def evaluate_demo_model():
    """Return holdout metrics for the reproducible synthetic example dataset."""
    data = make_dataset()
    x_train, x_test, y_train, y_test = train_test_split(
        data[:, :6], data[:, 6].astype(int), test_size=.2,
        random_state=17, stratify=data[:, 6].astype(int),
    )
    model = make_pipeline().fit(x_train, y_train)
    probabilities = model.predict_proba(x_test)[:, 1]
    predicted = (probabilities >= .5).astype(int)
    return {
        'accuracy': accuracy_score(y_test, predicted),
        'precision': precision_score(y_test, predicted, zero_division=0),
        'recall': recall_score(y_test, predicted, zero_division=0),
        'f1': f1_score(y_test, predicted, zero_division=0),
        'roc_auc': roc_auc_score(y_test, probabilities),
    }


def feature_relevance():
    """Group standardized model coefficients into a readable relative-strength chart."""
    model = get_model()
    coefficients = model.named_steps['classifier'].coef_[0]
    numeric_weights = [abs(float(value)) for value in coefficients[:len(NUMERIC)]]
    categories = model.named_steps['features'].named_transformers_['categories'].categories_
    categorical_weights = []
    categorical_directions = []
    offset = len(NUMERIC)
    for values in categories:
        weights = [float(value) for value in coefficients[offset:offset + len(values)]]
        categorical_weights.append(max(weights) - min(weights))
        categorical_directions.append((str(values[int(np.argmax(weights))]), str(values[int(np.argmin(weights))])))
        offset += len(values)
    weights = numeric_weights + categorical_weights
    maximum = max(weights) or 1.0
    result = []
    for index, key in enumerate(FEATURES):
        title, description, interpretation = FEATURE_GUIDE[key]
        if index < len(NUMERIC):
            direction = 'Higher values lower risk' if coefficients[index] < 0 else 'Higher values raise risk'
        else:
            high, low = categorical_directions[index - len(NUMERIC)]
            direction = '{} lower · {} higher'.format(low, high)
        result.append({
            'key': key, 'title': title, 'description': description,
            'interpretation': interpretation, 'direction': direction,
            'strength': round(weights[index] / maximum * 100),
        })
    return sorted(result, key=lambda item: item['strength'], reverse=True)
