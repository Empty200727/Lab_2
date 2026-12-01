FROM python:3.13-slim
WORKDIR /app
ENV PYTHONIOENCODING=utf-8
COPY requirements.txt .
RUN python -m pip install --no-cache-dir -r requirements.txt
COPY particle_lab ./particle_lab
COPY main.py .
CMD ["python", "main.py"]
