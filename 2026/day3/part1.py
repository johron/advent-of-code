input_map = []

with open("input.txt") as f:
    input_map = f.read().splitlines()

for i, line in enumerate(input_map):
    input_map[i] = list(line)


def find_horiz_neighbour(line, cur) -> int:
    spacing = 0
    for char in line[(cur + 1) :]:
        if char == "#":
            return spacing
        else:
            spacing += 1
    return -1


def find_all_horiz_neighbours(line, cur) -> list[int]:
    spacings = []
    spacing = 0

    line = line[(cur + 1) :]

    for i, char in enumerate(line):
        if char == "#":
            spacings.append(spacing)
            spacing += 1
        else:
            spacing += 1
    return spacings


squares = 0
for i, line in enumerate(input_map):
    for j, c in enumerate(line):
        if c != "#":
            continue

        all_spacings = find_all_horiz_neighbours(line, j)
        for spacing in all_spacings:
            if (
                len(input_map) <= i + spacing + 1
            ):  # there is not neighbouring tree in bottom left corner
                continue

            vert_neighbour_line = input_map[i + spacing + 1]
            if len(vert_neighbour_line) == 0:
                continue

            if vert_neighbour_line[j] != "#":
                continue

            if (
                len(vert_neighbour_line) < j + spacing + 1
                or vert_neighbour_line[j + spacing + 1] != "#"
            ):
                # there is not a neighbouring tree in the bottom right corner
                continue

            squares += 1

print(squares)
