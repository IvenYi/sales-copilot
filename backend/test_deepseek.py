import asyncio
import sys
sys.path.insert(0, '.')

from app.services.ai_service import deepseek_service

async def test_api():
    try:
        print("Testing DeepSeek API connection...")
        print(f"API Key: {deepseek_service.api_key[:10]}...")
        print(f"API Base: {deepseek_service.api_base}")

        # Test chat completion
        print("\nTesting chat completion...")
        messages = [
            {"role": "system", "content": "You are a helpful assistant."},
            {"role": "user", "content": "Say hello in one sentence."}
        ]
        response = await deepseek_service.chat_completion(messages, temperature=0.7, max_tokens=100)
        print("SUCCESS! Chat completion works!")
        print(f"Response: {response}")

        return True
    except Exception as e:
        print(f"FAILED: {str(e)}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    result = asyncio.run(test_api())
    sys.exit(0 if result else 1)
