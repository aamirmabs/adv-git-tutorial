def multiply(a, b): return a * b

def subtract(a, b):
    return a - b if a > b else b - a  # BUG: always abs, wrong for negatives

# Optimized
