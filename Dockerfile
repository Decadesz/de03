FROM python:3.12-slim
WORKDIR /app
RUN pip install --no-cache-dir PyMySQL==1.1.2
COPY app.py .
EXPOSE 8000
CMD ["python","-u","app.py"]
