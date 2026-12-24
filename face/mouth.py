import random

current = 0.5
target = 0.5
next_time = random.randint(100, 150)  

def get_mouth_openness(now):
    global current, target, next_time
    if now >= next_time:
        target = random.randint(1, 10) / 10
        next_time = now + random.randint(100, 150)    
    current = current + (target - current) * 0.3
    return current