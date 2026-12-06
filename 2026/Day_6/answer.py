from collections import deque, defaultdict


def Middle_ID(input):

    conn = defaultdict(list)
    for line in input:
        src, dsts = line.split("-")
        for dst in dsts.split(","):
            conn[src].append(dst)
            conn[dst].append(src)
    visited = set()
    outside_edge = deque()

    for pixie in conn:
        if len(conn[pixie]) < 4:
            outside_edge.append(pixie)
            visited.add(pixie)

    Middle_id = 0
    while outside_edge:
        current = outside_edge.popleft()
        Middle_id = current

        for src in conn[current]:
            if src not in visited:
                visited.add(src)
                outside_edge.append(src)

    return Middle_id, conn


def get_distance(conn, start_id, target_id):

    queue = deque([(start_id, 0)])
    visited = {start_id}

    while queue:
        current, dist = queue.popleft()
        if current == target_id:
            return dist

        for i in conn[current]:
            if i not in visited:
                visited.add(i)
                queue.append((i, dist + 1))


def unfold_grid(conn):
    placed = set()

    corner = next(pixie for pixie in conn if len(conn[pixie]) == 2)
    row0 = [corner]
    placed.add(corner)

    curr = conn[corner][0]
    while True:
        row0.append(curr)
        placed.add(curr)

        if len(conn[curr]) == 2:
            break

        for i in conn[curr]:
            if i not in placed and len(conn[i]) < 4:
                curr = i
                break

    grid = [row0]
    while len(placed) < len(conn):
        prev_row = grid[-1]
        new_row = []

        for light in prev_row:
            for i in conn[light]:
                if i not in placed:
                    new_row.append(i)
                    placed.add(i)
                    break

        grid.append(new_row)

    pos = {}
    for r, row in enumerate(grid):
        for c, pixie in enumerate(row):
            pos[pixie] = (r, c)

    return pos


def find_target_coords(pos, target_id="2026"):
    transforms = [
        lambda r, c: (r, c),
        lambda r, c: (r, -c),
        lambda r, c: (-r, c),
        lambda r, c: (-r, -c),
        lambda r, c: (c, r),
        lambda r, c: (c, -r),
        lambda r, c: (-c, r),
        lambda r, c: (-c, -r),
    ]

    p1 = pos["1"]
    p2 = pos["2"]
    p3 = pos["3"]
    pt = pos[target_id]

    for t in transforms:
        x1, y1 = t(*p1)
        x2, y2 = t(*p2)
        x3, y3 = t(*p3)

        dx = 47 - x1
        dy = 30 - y1

        if (x2 + dx, y2 + dy) == (29, 59) and (x3 + dx, y3 + dy) == (56, 35):
            xt, yt = t(*pt)
            return (xt + dx, yt + dy)


if __name__ == "__main__":
    all_numbers = []
    with open("input.txt", "r", encoding="utf-8") as file:
        lines = [line.strip() for line in file if line.strip()]

    middle_id, conn = Middle_ID(lines)

    print(middle_id)
    pos = unfold_grid(conn)

    coordinates = find_target_coords(pos)

    print(coordinates)
