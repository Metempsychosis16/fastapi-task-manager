#!/usr/bin/python3

import json 

from app.redis_client import redis_client


def get_cache(key):

    data=redis_client.get(key)

    if data:
        return json.loads(data)
    

    return None

def set_cache(key,value,expire=300):

    redis_client.set(key,json.dumps(value),ex=expire)

