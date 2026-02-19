import math
import random
from typing import List, Tuple

#returns the distance between two items
def distance(tpl1: Tuple[int,int], tpl2 : Tuple[int,int])-> float:
    return math.sqrt(math.pow(tpl1[0] - tpl2[0],2)+ math.pow(tpl1[1]-tpl2[2],2))

class Percept:
    def __init__(self, lstDetails: List):
        self._details = lstDetails #grid
    def __repr__(self)-> str:
        return f"{self._details}"
    def __getitem__(self,intIndex:int):
        return self._details[intIndex]
    @property
    def details(self)-> List:
        return self._details
    
class Entity:
    def __init__(self, environment,strKey: str, strPath:str):
        r = random.randrange(environment.size)