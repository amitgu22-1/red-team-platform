FROM python:3.11

WORKDIR /app

RUN pip install pyrit requests pandas streamlit

COPY . .

CMD ["python", "main.py"]