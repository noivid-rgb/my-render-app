FROM python:3.12-slim

# Set the working directory inside the container
WORKDIR /app

# Install Flask and Gunicorn first to leverage Docker layer caching
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy the Flask application code
COPY app.py .

# Expose port 5000
EXPOSE 5000

# Start Gunicorn serving `app` from `app.py` on port 5000
CMD ["gunicorn", "--bind", "0.0.0.0:5000", "app:app"]
