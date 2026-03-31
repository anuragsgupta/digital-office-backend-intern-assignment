# Project: ISRO Moon Rover Simulation
## 1. Approach & Logic

- **Coordinate System**: I use a standard Cartesian grid where (0,0) represents the bottom-left corner and the first line of input defines the upper right boundary
- **Direction Management**: I used an array with modulo concept to rotate the rover's directions
    - List: [North, East, South, West] to represent directions with a pointer mapping the rover's current facing direction
    - Left move: `dir_index = (dir_index - 1) % 4`
    - Right move: `dir_index = (dir_index + 1) % 4`
- **Movement Logic**: Based on the current direction, I increment/decrement row and column accordingly

## 2. Edge Case Handling

- **Boundary Constraints**: Implemented boundary checks to ensure the rover's coordinates don't exceed the given constraints (e.g., `y < max_y`)

**Time Complexity**: O(n) where n is the number of moves
