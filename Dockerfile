# # 🐍 Step 1 — Base image
# FROM python:3.11.6

# # 🧩 Step 2 — Set working directory
# WORKDIR /app

# # 🧹 Step 3 — System updates & clean up cache
# RUN apt-get update && apt-get install -y \
#     build-essential \
#     curl \
#     && rm -rf /var/lib/apt/lists/*

# # 🚀 Step 4 — Speed up pip installs (optional mirror)
# RUN pip config set global.index-url https://pypi.tuna.tsinghua.edu.cn/simple

# # 💾 Step 5 — Copy dependency file
# COPY requirements.txt .

# # 🧠 Step 6 — Install all Python dependencies
# RUN pip install --no-cache-dir -r requirements.txt

# # 📦 Step 7 — Copy the rest of your app
# COPY . .

# # 🌍 Step 8 — Expose FastAPI port
# EXPOSE 8000

# # 🧠 Step 9 — Environment vars
# ENV PYTHONUNBUFFERED=1
# ENV PYTHONDONTWRITEBYTECODE=1

# # 🎯 Step 10 — Run FastAPI
# CMD ["uvicorn", "backend.main:app", "--host", "0.0.0.0", "--port", "8000"]


# =====================================
#  HR Assistant - Dockerfile
# =====================================

# # 🧩 Step 1 — Use an official lightweight Python image
# FROM python:3.11.6

# # 🧩 Step 2 — Set working directory inside container
# WORKDIR /app

# # 🧩 Step 3 — Copy requirements first (for layer caching)
# COPY requirements.txt .

# # 🧩 Step 4 — Install dependencies
# RUN pip install --no-cache-dir -r requirements.txt


# COPY .env ./
# # 🧩 Step 5 — Copy project files
# COPY . .

# # 🧩 Step 6 — Copy data folder for FAISS index and embeddings
# COPY backend/data ./data

# # 🧩 Step 6 — Expose the port FastAPI runs on
# EXPOSE 8000

# # 🧩 Step 7 — Run FastAPI server
# CMD ["uvicorn", "backend.main:app", "--host", "0.0.0.0", "--port", "8000"]



# 🧩 Step 1 — Use an official lightweight Python image
FROM python:3.11-slim

# 🧩 Step 2 — Set working directory inside container
WORKDIR /app

# 🧩 Step 3 — Copy requirements first (for caching)
COPY requirements.txt .

# 🧩 Step 4 — Install dependencies
RUN pip install --no-cache-dir -r requirements.txt

# 🧩 Step 5 — Copy all project files (includes .env, backend/, frontend/, data/)
COPY . .

# 🧩 Step 6 — Set environment variable so imports work (backend is inside /app)
ENV PYTHONPATH=/app/backend

# 🧩 Step 7 — Expose the port FastAPI runs on
EXPOSE 8000

# 🧩 Step 8 — Run FastAPI server
CMD ["uvicorn", "backend.main:app", "--host", "0.0.0.0", "--port", "8000"]
