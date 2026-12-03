# Randomness
import random
for _ in range(3):
    random.seed(42)
    print([random.randint(0, 100) for _ in range(5)])

# Unpredictability
import secrets
for _ in range(3):
    random.seed(42)
    print([secrets.randbelow(101) for _ in range(5)])