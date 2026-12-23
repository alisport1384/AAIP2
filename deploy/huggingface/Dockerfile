FROM python:3.13-slim
RUN useradd -m -u 1000 user
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir --prefer-binary -r requirements.txt
COPY --chown=user:user . .
USER user
ENV HOME=/home/user HOSTING_LABEL=huggingface-docker
EXPOSE 7860
CMD ["uvicorn", "server:app", "--host", "0.0.0.0", "--port", "7860", "--no-access-log", "--limit-concurrency", "12"]
