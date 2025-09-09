import random
import redis.asyncio as redis
from app.core.config import settings

class OTPService:
    def __init__(self):
        self._redis = redis.Redis(host=settings.REDIS_HOST, port=settings.REDIS_PORT, db=settings.REDIS_DB)

    async def generate_and_store(self, key: str) -> str:
        code = "".join(str(random.randint(0, 9)) for _ in range(settings.OTP_DIGITS))
        await self._redis.setex(f"otp:{key}", settings.OTP_TTL_SECONDS, code)
        return code

    async def verify(self, key: str, code: str) -> bool:
        stored = await self._redis.get(f"otp:{key}")
        if not stored:
            return False
        ok = stored.decode() == code
        if ok:
            await self._redis.delete(f"otp:{key}")
        return ok

otp_service = OTPService()
