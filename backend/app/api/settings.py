from fastapi import APIRouter, HTTPException
from ..schemas.settings import SettingsUpdate, SettingsResponse
from ..config import settings
import os

router = APIRouter(prefix="/settings", tags=["settings"])


@router.get("", response_model=SettingsResponse)
def get_settings():
    """获取系统设置（不返回完整的 API Key）"""
    api_key = settings.DEEPSEEK_API_KEY

    return SettingsResponse(
        deepseek_api_key_configured=bool(api_key and api_key != "your_api_key_here"),
        deepseek_api_key_preview=f"{api_key[:10]}..." if api_key and len(api_key) > 10 else None,
        wechat_sync_directory=settings.WECHAT_SYNC_DIRECTORY,
        auto_sync=False,
        sync_interval=15
    )


@router.put("")
def update_settings(settings_update: SettingsUpdate):
    """更新系统设置"""
    env_path = os.path.join(os.path.dirname(__file__), "../../.env")

    # 读取现有的 .env 文件
    env_lines = []
    if os.path.exists(env_path):
        with open(env_path, 'r', encoding='utf-8') as f:
            env_lines = f.readlines()

    # 更新配置
    updated = False
    new_lines = []

    for line in env_lines:
        line = line.strip()
        if not line or line.startswith('#'):
            new_lines.append(line)
            continue

        # 更新 DeepSeek API Key
        if settings_update.deepseek_api_key and line.startswith('DEEPSEEK_API_KEY='):
            new_lines.append(f'DEEPSEEK_API_KEY={settings_update.deepseek_api_key}')
            updated = True
        # 更新微信同步目录
        elif settings_update.wechat_sync_directory and line.startswith('WECHAT_SYNC_DIRECTORY='):
            new_lines.append(f'WECHAT_SYNC_DIRECTORY={settings_update.wechat_sync_directory}')
            updated = True
        else:
            new_lines.append(line)

    # 如果是新增配置
    if settings_update.deepseek_api_key and not any('DEEPSEEK_API_KEY=' in line for line in new_lines):
        new_lines.append(f'DEEPSEEK_API_KEY={settings_update.deepseek_api_key}')
        updated = True

    if settings_update.wechat_sync_directory and not any('WECHAT_SYNC_DIRECTORY=' in line for line in new_lines):
        new_lines.append(f'WECHAT_SYNC_DIRECTORY={settings_update.wechat_sync_directory}')
        updated = True

    # 写回文件
    if updated:
        with open(env_path, 'w', encoding='utf-8') as f:
            f.write('\n'.join(new_lines))

        # 更新内存中的配置（需要重启才能完全生效）
        if settings_update.deepseek_api_key:
            settings.DEEPSEEK_API_KEY = settings_update.deepseek_api_key
        if settings_update.wechat_sync_directory:
            settings.WECHAT_SYNC_DIRECTORY = settings_update.wechat_sync_directory

    return {
        "message": "设置已更新，部分配置需要重启后端服务才能生效",
        "updated": updated
    }


@router.post("/test-api-key")
async def test_api_key(api_key: str):
    """测试 DeepSeek API Key 是否有效"""
    from ..services.ai_service import DeepSeekService

    try:
        # 创建临时服务实例测试
        temp_service = DeepSeekService()
        temp_service.api_key = api_key

        # 测试调用
        messages = [
            {"role": "user", "content": "Hello"}
        ]
        await temp_service.chat_completion(messages, max_tokens=10)

        return {
            "valid": True,
            "message": "API Key 有效"
        }
    except Exception as e:
        return {
            "valid": False,
            "message": f"API Key 无效: {str(e)}"
        }
