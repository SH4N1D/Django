# Signal — Customer Churn Classification

A complete Django and machine-learning project that estimates customer churn risk from service and account signals. It includes a responsive HTML/CSS dashboard, validated assessment form, saved prediction history, CSV export, and a scikit-learn logistic regression pipeline.

## Why this project

Subscription businesses spend heavily to acquire customers. A churn-risk classification can help a retention team prioritize a timely service check-in, understand common warning signals, and evaluate retention strategies. This project demonstrates the full path from input data through a trained classifier to a usable web application.

## Important data note

The bundled model trains itself on 5,000 reproducible **synthetic** examples when the first prediction is made. The examples encode plausible patterns to make the application work immediately; they are not observations from real customers and the scores are not validated business forecasts. No customer dataset is bundled. Before using this for operational decisions, replace the generator in `classifier/ml.py` with a properly licensed, representative dataset, define churn consistently, evaluate on held-out and time-based data, calibrate scores, and review fairness, privacy, and applicable requirements. Keep a human in the decision loop.

## Features

- Logistic regression classification with numeric scaling and categorical one-hot encoding.
- Probability score and a readable `At risk` / `Likely to stay` result.
- Responsive dashboard with saved-assessment counts and recent activity.
- Model guide with a relative feature-relevance chart, attribute descriptions, score explanation, and practical usage steps.
- Customer assessment input with validation and optional reference ID.
- Persistent SQLite history, searchable in Django admin, with CSV export and clear-history action.
- Django CSRF protection and server-side validation.

### Model inputs

`tenure`, `monthly_charges`, `support_tickets`, `contract`, `internet_service`, and `payment_method`.

The training label is generated from a simulated churn probability. The app uses a 0.50 probability threshold for its two displayed classes. This is a teaching choice, not a threshold optimized for a real retention team.

## Run locally

From this folder, create and activate a virtual environment, then install dependencies:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Open <http://127.0.0.1:8000/>. Assessments are saved to the local SQLite database. To use Django admin, create an administrator with `python manage.py createsuperuser` and visit `/admin/`.

To see accuracy, precision, recall, F1, and ROC-AUC on a reproducible held-out synthetic sample, run `python manage.py evaluate_demo_model`. These metrics only describe the generated example data.

## Deploy on Render

Set Render's **Root Directory** to the folder containing `manage.py` and `requirements.txt` (the `ai` folder if the repository contains this project as a subfolder). Use `bash build.sh` as the build command and `gunicorn ai.wsgi:application` as the start command. Add a `SECRET_KEY` environment variable in Render; do not commit the production secret. `.python-version` selects Python 3.12.11 so the build uses a version compatible with the project dependencies instead of Render's changing default.

## Project structure

```text
ai/
├── ai/                    # Django project settings and root routes
├── classifier/            # Model, form, ML pipeline, views, migration
├── static/classifier/     # Responsive styles
├── templates/classifier/  # Dashboard, assessment, and history pages
├── manage.py
└── requirements.txt
```

## Suggested next data-science steps

1. Acquire a lawful, documented churn dataset and document the observation window and churn definition.
2. Split by time (and customer where appropriate) to avoid leakage; compare a baseline with logistic regression and tree-based models.
3. Report precision, recall, F1, ROC-AUC, PR-AUC, calibration, and the confusion matrix at an explicitly selected threshold.
4. Examine performance across relevant customer groups, document limitations, and monitor drift before deployment.
