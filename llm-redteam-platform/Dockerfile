FROM python:3.10

WORKDIR /app
COPY . .

RUN pip install requests garak promptfoo

CMD ["bash", "pipeline/run_pipeline.sh"]