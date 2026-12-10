from collections import Counter
def openfile(file_path: str) -> str:
    contents = ""
    with open(file_path, "r") as f:
        content = f.read().rstrip()
    return content

def choochoo(contents, waypoints, step, current) -> int:
    for content in contents:
        current = waypoints.find(current)
        destination = waypoints.find(content)
        distance = destination - current

        if distance <= 0:
            step += (len(waypoints) - abs(distance))
        else:
            step += distance
        current = content
    return step

def part1(file_path: str, waypoints: str, current: str, step: int) -> int:
    contents = openfile(file_path)
    return choochoo(contents, waypoints, step, current)

def part2(file_path: str, waypoints: str, current: str, step: int) -> int:
    contents = "".join(sorted(openfile(file_path)))

    #sort in order r, v, b, g, y, o
    counter = Counter(contents)
    contents = ""
    for char in "rvbgyo":
        contents += char * counter[char]

    return choochoo(contents, waypoints, step, current)

def main():
    file_path = "input.txt"
    waypoints = "roygbv"
    current = 'r'
    step = 0
    result1 = part1(file_path, waypoints, current, step)
    result2 = part2(file_path, waypoints, current, step)
    print(result1)
    print(result2)

main()


