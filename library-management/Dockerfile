FROM python:3.12-slim

WORKDIR /app

COPY requirements.txt .

# dependencies
RUN pip install --no-cache-dir -r requirements.txt

# copy application files
COPY . .

# flasks port
EXPOSE 5000

# start application
CMD ["python", "run.py"]