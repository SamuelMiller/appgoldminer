"""Application configuration."""

import os
from dotenv import load_dotenv

load_dotenv()


class Config:
    """Flask configuration loaded from environment variables."""

    SECRET_KEY = os.getenv("FLASK_SECRET_KEY", "dev-fallback-secret")
    ZAI_API_KEY = os.getenv("ZAI_API_KEY", "")
    ZAI_BASE_URL = os.getenv("ZAI_BASE_URL", "https://open.bigmodel.cn/api/paas/v4")
    ZAI_MODEL = os.getenv("ZAI_MODEL", "glm-4")
    CACHE_TTL_SECONDS = 1800  # 30 minutes
