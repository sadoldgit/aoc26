def solve(ids, is_most_used=True):
    lager = {}
    for iid in ids:
        if iid in lager:
            lager[iid] += 1
        else:
            lager[iid] = 1
    tmp = sorted([(v, k) for k, v in lager.items()], reverse=is_most_used)
    return tmp[0][1] * tmp[1][1] * tmp[2][1]
   

def main():
    with open('input.txt') as f:
        ids = [int(l.strip()) for l in f.readlines()]
    print(f'Part1: {solve(ids)}')
    print(f'Part2: {solve(ids, False)}')

if __name__ == '__main__':
    main()