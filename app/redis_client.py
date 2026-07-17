#!/usr/bin/python3

from app.config import REDIS_HOST,REDIS_PORT

import redis

redis_client = redis.Redis(
        host=REDIS_HOST,
        port=int(REDIS_PORT),
        decode_responses=True)


