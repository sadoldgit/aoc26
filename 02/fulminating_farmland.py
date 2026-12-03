WP_SEQ = 'roygbv'


def gen_waypoints():
    cur = -1
    while True:
        cur = (cur + 1) % 6
        yield WP_SEQ[cur]   


def part1(program):
    distance = 0
    waypoints = gen_waypoints()
    waypoint = next(waypoints)
    for instruction in program:
        while True:
            distance += 1
            waypoint = next(waypoints)
            if waypoint == instruction:
                break
    return distance


def _rearange(program):
    icnt = {}
    program2 = ''
    # instruction pool
    for instruction in program:
        if instruction in icnt:
            icnt[instruction] += 1
        else:
            icnt[instruction] = 1
    # replacement preferences
    r_pref = {}
    tmpseq = WP_SEQ + WP_SEQ
    wpslen = len(WP_SEQ)
    for i in range(wpslen):
        # roygbv+roygbv and reverse, e.g. r: rvbgyo
        r_pref[WP_SEQ[i]] = tmpseq[i+wpslen:i:-1]
    curr_i = 'r'
    while curr_i:
        nr_curr_i = icnt.get(curr_i, 0)
        program2 += curr_i * nr_curr_i
        icnt[curr_i] = 0
        # get preferred instruction
        for c in r_pref[curr_i]:
            if icnt.get(c, 0) > 0:
                curr_i = c
                break
        else:
            curr_i = None
    return program2


def part2(program):
    return part1(_rearange(program))     


def main():
    with open('input.txt') as f:
        program = f.read().strip()
    print(f'Part1: {part1(program)}')
    print(f'Part 2: {part2(program)}')
    

if __name__ == '__main__':
    main()