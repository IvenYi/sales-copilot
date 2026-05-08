from pydantic import BaseModel
from typing import Optional


class SettingsUpdate(BaseModel):
    deepseek_api_key: Optional[str] = None
    wechat_sync_directory: Optional[str] = None
    auto_sync: Optional[bool] = None
    sync_interval: Optional[int] = None


class SettingsResponse(BaseModel):
    deepseek_api_key_configured: bool
    deepseek_api_key_preview: Optional[str] = None
    wechat_sync_directory: Optional[str] = None
    auto_sync: bool = False
    sync_interval: int = 15
