FROM python:3.11-slim

WORKDIR /app/ML_Model

COPY ML_Model/requirements.txt ./requirements.txt
RUN pip install --no-cache-dir -r requirements.txt

COPY ML_Model/src/predict.py ./src/predict.py
COPY ML_Model/src/gbr.pkl ./src/gbr.pkl

CMD ["python", "src/predict.py"]
