lines = [line.strip() for line in open("inputs/Day01.txt", "r")]

def partOneAndTwo():
    freq = {}
    for line in lines:
        freq[int(line)] = freq.setdefault(int(line), 0) + 1
    sortedFreq = list(dict(sorted(freq.items(), key=lambda item: item[1], reverse=True)).keys())
    print("Part 1:", sortedFreq[0] * sortedFreq[1] * sortedFreq[2])
    print("Part 2:", sortedFreq[-1] * sortedFreq[-2] * sortedFreq[-3])

partOneAndTwo()