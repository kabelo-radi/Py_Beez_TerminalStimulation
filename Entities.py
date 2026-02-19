import math
import random
from typing import Tuple
from States import AgentState

class Agent():
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.health = 100
        self.energy = 100
        self.pollen = 0
        self.state = AgentState.WANDER

    # should give the position other enetity
    def move_to(self, target):
        self.x, self.y = target

    # with position provided move toward the enetity
    def move_toward(self, target):
        dx = target[0] - self.x
        dy = target[1] - self.y
        to_x = self.x + (1 if dx > 0 else -1 if dx < 0 else 0)
        to_y = self.y + (1 if dy > 0 else -1 if dy < 0 else 0)
        self.x, self.y = to_x, to_y

    #sense the type of enentity
    def sense(self, items):
        for item in items:
            if abs(item[0] - self.x) <= 1 and abs(item[1] - self.y) <= 1:
                return item
            return None
        
    # Draws the environment using Colour Windows OS esacape characters, the colours this may not appear
    def place_enetities(grid: list,bees: Tuple, threats: Tuple, flowers: Tuple, hive_pos: Tuple)-> None:
        new_grid = [['.' for _ in range(grid)]for _ in range(grid)]
        hx, hy = hive_pos # pink for Hive

        new_grid[hx][hy] = '\033[95mH\033[0m' # 'H"

        for fx, fy in flowers:
            new_grid[fx][fy] = '\033[32mF\033[0m' # 'F'

        for tx, ty in threats:
            new_grid[tx][ty] = '\033[31mT\033[0m' # 'T'

        # Yellow B
        for bee in bees:
            if AgentState != AgentState.DEAD:
                bx, by = bee.x, bee.y
                new_grid[bx][by] = '\033[33mB\033[0m' # 'B'
            else:
                bx, by = bee.x, bee.y
                new_grid[bx][by] = 'B'
            
        print("\nEnvironment:")
        for row in new_grid:
            print(' '.join(row))

class Bee(Agent):
    def move(self, bee_pos, hive_pos,flowers,threats,pheromones):
        if self.state == AgentState.DEAD:
            return
        
        self.energy -= 1

        if self.energy <= 0 or self.health <= 0:
            self.state = AgentState.DEAD
            return
        # when the agents reach the max position or min position it stops moving
        # this should allow it to move around
        if self.x == 19 or self.y == 19:
            self.random_move(bee_pos)
        if self.x == 0 or self.y == 0:
            self.random_move(bee_pos)
        #if self.x == 19 and self.y == 19:
            #self.random_move(bee_pos)
        #if self.x == 0 and self.y == 0:
            #self.random_move(bee_pos)

        nearby_threats, nearby_flowers, nearby_pollen = self.sense(threats), self.sense(flowers) ,self.sensor_pollen(flowers)
        on_pheromone = pheromones[self.x][self.y] > 0
        # This is the State selection function or move function
        if self.state == AgentState.WANDER:
            if nearby_pollen:
                self.state = AgentState.FORAGE
                self.move_toward(nearby_pollen)
            elif nearby_threats:
                self.state = AgentState.ATTACK
                self.move_toward(nearby_threats)
            elif nearby_flowers:
                self.state = AgentState.FORAGE
                self.move_toward(nearby_flowers)
            elif on_pheromone:
                self.state = AgentState.ATTACK
            else:
                self.random_move(bee_pos)

        elif self.state == AgentState.FORAGE:
            if nearby_flowers:
                self.move_to(nearby_flowers)
                flowers.remove(nearby_flowers)
                self.pollen += random.randint(1,3)
                if bee_pos == flowers:
                    self.pollen += random.randint(1,3)
                    self.random_move(bee_pos)
            elif self.pollen > 0:
                self.move_toward(hive_pos)
            else:
                if bee_pos == hive_pos:
                    self.pollen = 0
                    self.energy = 100
                    self.state = AgentState.WANDER
                    self.random_move(bee_pos)
                    
        elif self.state == AgentState.ATTACK:
            if nearby_threats:
                self.move_to(nearby_threats)
                threats.remove(nearby_threats)
                self.health -= 20
                self.release_pheromones(pheromones)
                self.random_move(bee_pos)
            elif on_pheromone:
                self.random_move(bee_pos)
            else:
                self.state = AgentState.WANDER
        elif bee_pos == hive_pos:
            self.random_move(bee_pos)
            self.state = AgentState.WANDER
            self.pollen = 0
            self.energy = 100

    def random_move(self, grid):
        direction = [(-1,0), (1,0), (0,-1),(0,1)]
        #direction = random.randint(-2,2) 
        # fly is used to fly over another
        fly = [(0,-2), (3,0), (-2,0),(0,3)]
        random.shuffle(fly)
        random.shuffle(direction)

        # if its not a bee move normally but if another bee fly over or jump over
        for dx, dy in direction:
            nx, ny = self.x + dx, self.y +dy
            if 0 <= nx < len(grid) and 0 <= ny < len(grid[0]) and grid[nx][ny] != 'B':
                self.x, self.y = nx, ny
                break
        for fx, fy in fly:
            if 0 <= nx < len(grid) and 0 <= ny < len(grid[0]) and grid[nx][ny] == 'B':
                self.x, self.y = fx, fy
                break
    
    # Due to the large grid the bee should sense 2x2 or 2 blocks around it 
    def sensor_pollen(self, items):
        for item in items:
            if abs(item[0] - self.x) <= 2 and abs(item[1] - self.y) <= 2:
                return item
            return None
    
    def release_pheromones(self, pheromones):
        for i in range(len(pheromones)):
            for j in range(len(pheromones[0])):
                dist = math.sqrt((self.x - i)**2 + (self.y -j)**2)
                strength = max(0, 10 - int(dist))
                pheromones[i][j] = max(pheromones[i][j], strength)