FROM python:3.11-slim
WORKDIR /app

# 🧩 Install netcat so wait_for_db.sh can use 'nc'
RUN apt-get update && apt-get install -y netcat-traditional && rm -rf /var/lib/apt/lists/*


COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
# Copy the DB wait script into container and make it executable
COPY wait_for_db.sh /app/wait_for_db.sh
RUN chmod +x /app/wait_for_db.sh

# Expose the application port
EXPOSE 8000

# Run the wait script (this will wait for DB, migrate, then start Gunicorn)
CMD ["/app/wait_for_db.sh"]