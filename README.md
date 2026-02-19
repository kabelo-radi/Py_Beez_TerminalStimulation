a finite state machine based agent simulating  a bee collecting nectar.
A Finite State Machine to control a simple turn based simulation 
of bees attempting to find pollen and defend the hive. The environment 
takes the form of a two-dimensional grid containing:
One hive, Several bees, Several flowers, & Several threats.
the bees may move one space in any direction in a given
The bee has both health (starting at 100), energy (starting at 0), and pollen 
(starting at 0). Each movement decreases its energy by 1. If a bee’s energy or health reaches 0 it dies.

If the bee is in the Wandering state it will move one space in any random 
direction. It cannot occupy the same space as another bee but can occupy the 
same space as the hive or a threat.
• If the bee is in the Wandering state and is within 1 space from a flower it 
switches to the Foraging state
• If the bee is in the Foraging state and has no pollen it moves over the flower and 
receives 1 pollen and full energy. If it already has pollen, it moves one space 
closer to the hive.
• When the bee returns to the hive its pollen is removed, its health is restored, and 
it switches to the Wandering state.

If a bee is in the Wandering state and there is a threat within 1 space, it switches to the 
Attacking state.
• A bee in the Attacking state will move on top of a randomly selected nearby threat, 
removing it and losing 10 health. When a bee removes a threat, it releases attack 
pheromones in a 10 square radius. The pheromones are strongest around the been but 
get weaker the further away from the bee you go. At each turn the strength of the 
pheromones go down by 1. Hint use a separate grid for pheromone strength.
• If a bee is in the Wandering state and moves over pheromones it switches to the 
Attacking state.
• A bee in the Attacking state will move randomly if there are no threats within 1 space 
around it.
• If there are no threats and no pheromones nearby the bee returns to the Wandering 
state.