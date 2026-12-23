def get_openness(now): 
    t = now%3000
    if t < 170:
        if t < 85:
            return 0.1 + 0.9*((85-(t))/85)
        else:
            return 0.1 + 0.9*(((t)-85)/85)
    return 1
