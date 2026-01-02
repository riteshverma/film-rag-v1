import math
from datetime import datetime

CURRENT_YEAR = datetime.now().year
LAMBDA = 0.15  # tune this

def time_decay_score(similarity, release_year):
    age = CURRENT_YEAR - release_year
    decay = math.exp(-LAMBDA * age)
    return round(similarity * decay, 4)
