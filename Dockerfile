# Step 1: Base Image (Python ka chhota version)
FROM python:3.9-slim

# Step 2: Work Directory set karo
WORKDIR /app

# Step 3: Requirements copy karo aur install karo
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Step 4: Baki code copy karo
COPY . .

# Step 5: Port expose karo
EXPOSE 5000

# Step 6: App run karo
CMD ["python", "app.py"]