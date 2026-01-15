FROM python:3.9-slim

WORKDIR /app

# Install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application code
COPY . .

# Expose port and run
EXPOSE 8000
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]

# # Install dependencies locally first (if not already done)
# pip install -r requirements.txt

# Run tests
# pytest

# docker build -t ml-service .

# docker run -d -p 8000:8000 ml-service

# curl -X POST "http://localhost:8000/predict" \
     # -H "Content-Type: application/json" \
     # -d '{"sepal_length": 5.1, "sepal_width": 3.5, "petal_length": 1.4, "petal_width": 0.2}'
