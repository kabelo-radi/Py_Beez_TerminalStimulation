from enum import Enum

class AgentState(Enum):
    WANDER = 'W'
    FORAGE = 'F'
    ATTACK = 'A'
    DEAD = 'D'

class State:
    def __init__(self, objAgent : AgentState):
        self._agent = objAgent
    
    def update(self):
        return AgentState

