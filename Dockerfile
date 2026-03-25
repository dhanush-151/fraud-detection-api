FROM python:3.10

WORKDIR /app

COPY . /app

RUN pip install fastapi uvicorn joblib scikit-learn pydantic xgboost

CMD ["uvicorn", "api:app", "--host", "0.0.0.0", "--port", "8000"]