FROM python:3.11-slim
WORKDIR /app

# 🧩 Install netcat so wait_for_db.sh can use 'nc'
RUN apt-get update && apt-get install -y netcat-traditional && rm -rf /var/lib/apt/lists/*

COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
COPY wait_for_db.sh /app/wait_for_db.sh
RUN chmod +x /app/wait_for_db.sh

EXPOSE 8000
CMD ["/app/wait_for_db.sh"]