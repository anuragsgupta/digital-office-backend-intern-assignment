def process_rover(grid, pos, moves):

    xy = grid.split()
    max_x = int(xy[0])
    max_y = int(xy[1])

    x, y, direction = pos.split()
    x, y = int(x), int(y)

    directions = ['N', 'E', 'S', 'W']
    dir_index = directions.index(direction)

    for move in moves:
        if move == 'L':
            dir_index = (dir_index - 1) % 4

        elif move == 'R':
            dir_index = (dir_index + 1) % 4

        elif move == 'M':
            if directions[dir_index] == 'N' and y < max_y:
                y += 1
            elif directions[dir_index] == 'E' and x < max_x:
                x += 1
            elif directions[dir_index] == 'S' and y > 0:
                y -= 1
            elif directions[dir_index] == 'W' and x > 0:
                x -= 1

    return f"{x} {y} {directions[dir_index]}"


def run_tests():

    grid = input().strip()

    pos1 = input().strip()
    moves1 = input().strip()

    pos2 = input().strip()
    moves2 = input().strip()

    print(process_rover(grid, pos1, moves1))
    print(process_rover(grid, pos2, moves2))

if __name__ == "__main__":
    run_tests()