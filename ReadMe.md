# 🚀 Setup Instructions

## **Option 1: With Docker** 
### 1. Clone project
```
git clone <repo-name>
cd Stock_test
```

### 2. Create .env file
```
cp .env.example .env
```
replace with real information

### 3. Run project
```
docker-compose up --build
```

### 4. Access API
http://localhost:8000/docs

## **Option 2: Without Docker (Local)** 

### 1. Open SQL Server Management Studio 
connect server and create database & tables by running through init.sql script.

### 2. Setup python 
Navigate to project
```
cd e:\data_engineer\Stock_Test
```

### 3. Create virtual environment
```
python -m venv venv
venv\Scripts\activate
```

### 4. Install dependencies
```
pip install -r requirements.txt
```

### 3. Configure .env

### 4. Run project

Option A: API only (test REST queries)
```
uvicorn src.api:app --reload --port 8000
```

Option B: Realtime Streaming data 
```
python src/main.py
```

Option C: Run both
