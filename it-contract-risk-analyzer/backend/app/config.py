api_key = "your_api_key_here"
model_name = "gpt-4.1"
environment = "development"
log_level = "info"
allowed_origins = ["http://localhost:3000", "https://your-frontend-domain.com"]
database_url = "sqlite:///./database.db"
upload_folder = "./uploads"
max_upload_size = 10 * 1024 * 1024  # 10 MB
risk_thresholds = {
    "low": 1,
    "medium": 5,
    "high": 10
}