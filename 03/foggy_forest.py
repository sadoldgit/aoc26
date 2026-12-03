def part1(fmap):
    xsize = len(fmap[0])
    ysize = len(fmap)
    sqres = 0
    for row in range(ysize):
        for col in range(xsize):
            if fmap[row][col] != '#':
                continue
            for x in range(col+1, xsize):
                if fmap[row][x] == '#':
                    width = x - col
                    if (row + width < ysize
                        and fmap[row + width][x] == '#'
                        and fmap[row + width][col] == '#'):
                            sqres += 1
    return sqres


def part2(fmap):
    xsize = len(fmap[0])
    ysize = len(fmap)
    def in_bounds(p):
        return (p[0] >= 0 and p[0] < xsize and p[1] >= 0 and p[1] < ysize)

    sqres = 0
    for row in range(ysize):
        for col in range(xsize):
            if fmap[row][col] != '#':
                continue
            for x in range(col+1, xsize):
                for y in range(row, ysize):
                    if fmap[y][x] == '#':
                        dx = x - col
                        dy = y - row
                        p3 = (x-dy, y+dx)
                        if not in_bounds(p3):
                            continue
                        if fmap[p3[1]][p3[0]] != '#':
                            continue
                        p4 = (p3[0]-dx, p3[1]-dy)
                        if not in_bounds(p4):
                            continue
                        if fmap[p4[1]][p4[0]] == '#':
                            sqres += 1
    return sqres


def main():
    with open('input.txt') as f:
        fmap = [list(line.strip()) for line in f.readlines()]
    print(f'Part1: {part1(fmap)}')
    print(f'Part2: {part2(fmap)}')

if __name__ == '__main__':
    main()