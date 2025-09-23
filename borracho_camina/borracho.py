import random

class Borracho:

    def __init__(self):
        pass


class BorrachoTradicional(Borracho):

    def __init__(self):
        super().__init__()

    def camina(self):
        return random.choice([(0,0,1), (0,0,-1), (0,1,0), (0,-1,0), (1,0,0), (-1,0,0)])