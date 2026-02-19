from Entities import Bee

class Environment:


    GRID_CONST = 20
    grid = [['.' for _ in range(20)] for _ in range(20)]
    pheromones = [[0 for _ in range(20)] for _ in range(20)]
    hive_pos = (11, 11)
    flowers = [(7,7), (15,15), (5,5), (16,17), (8,8)]
    threats = [(12,1), (17,17), (6,14), (2,10), (14,13)]
    bees = [Bee(18,1), Bee(18,18), Bee(3,18), Bee(14,14), Bee(3,3)]
        
    def act(self,turns: int)-> None:
        g, h, f, t = self.grid, self.hive_pos, self.flowers, self.threats, 

        b, gc, p = self.bees, self.GRID_CONST, self.pheromones


        for turn in range(turns):
            print(f"\nTurn {turn}")
            # the first loop update or creates the enetities
            for bee in b:
                print(f'Status: MODE<{bee.state}>, 🐝 -{bee} ,❤️  -{bee.health},  ⚡ -{bee.energy},  🌸 - {bee.pollen}, LOC -{bee.x,bee.y}')
                bee.move(g, h, f, t, p)
                if bee.energy <= 0:
                    break
            # draws the environment and the separate pheromones grid
            for i in range(20):
                for j in range(20):
                    p[i][j] = max(0, p[i][j] -1)
            Bee.place_enetities(gc, b, t, f, h)
            
            
