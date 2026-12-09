from collections import deque
from itertools import combinations, chain

f = '9.in'
# f = '9_test.in'
D = open(f).read().strip()
F = D.splitlines()
SIZE = len(F)

N, E, S, W = 1, 2, 4, 8

CHAR_TO_SHAPE = {
    '|': N | S,
    '-': E | W,
    'F': E | S,
    '7': S | W,
    'L': N | E,
    'J': N | W,
}
SHAPE_TO_CHAR = {
    v: k for k, v in CHAR_TO_SHAPE.items()
}
SHAPES = frozenset(CHAR_TO_SHAPE.values())

BOARD = {}
for i, row in enumerate(F):
    assert len(row) == SIZE
    for j, tile in enumerate(row):
        if tile == '#':
            continue
        if tile == '.':
            BOARD[(i, j)] = SHAPES.copy()
        else:
            shape = CHAR_TO_SHAPE[tile]
            BOARD[(i, j)] = frozenset({shape})


def single_shape(shapes):
    assert len(shapes) == 1
    return next(iter(shapes))


def shapes_str(shapes, unresolved_as_dot=False):
    if len(shapes) == 1:
        return SHAPE_TO_CHAR[single_shape(shapes)]
    if unresolved_as_dot:
        return '.'
    return ''.join([SHAPE_TO_CHAR[shape] for shape in shapes])


def print_board(board):
    grid = [['#' for _ in range(SIZE)] for _ in range(SIZE)]

    for (i, j), shapes in board.items():
        assert shapes
        grid[i][j] = shapes_str(shapes, unresolved_as_dot=True)

    for row in grid:
        print(''.join(row))
    print()


COSTS = {
    N | S: 2,
    E | W: 3,
    E | S: 5,
    S | W: 7,
    N | E: 11,
    N | W: 13,
}


def get_cost(board):
    total = 0
    for (i, j), shapes in board.items():
        if len(shapes) == 1:
            shape = single_shape(shapes)
            total += COSTS[shape] * (1 + i + 1000 * j)
    return total


print_board(BOARD)

DIR4_NESW = [
    (-1, 0, N, S),
    (0, 1, E, W),
    (1, 0, S, N),
    (0, -1, W, E),
]

NEIGHBOURS = {}
for i, j in BOARD:
    NEIGHBOURS[(i, j)] = [
        ((i + di, j + dj), direction, opposite)
        for di, dj, direction, opposite in DIR4_NESW
    ]


def deduce(board, initial_affected=None):
    if initial_affected is None:
        initial_affected = board

    queue = deque(initial_affected)
    queued = set(queue)

    while queue:
        pos = queue.popleft()
        queued.remove(pos)

        cur = board[pos]
        updated = cur.copy()

        for neighbour, direction, opposite in NEIGHBOURS[pos]:
            neighbours = board.get(neighbour, {0})

            remaining = set()
            for a in updated:
                for b in neighbours:
                    if bool(a & direction) == bool(b & opposite):
                        remaining.add(a)

            if not remaining:
                # invalid board
                return False

            updated = remaining

        if updated == cur:
            # nothing to change
            continue

        board[pos] = frozenset(updated)
        # print_board(BOARD)

        # propagate changes to neighbours - add them to processing queue
        for neighbour, _, _ in NEIGHBOURS[pos]:
            if neighbour in board and neighbour not in queued:
                queue.append(neighbour)
                queued.add(neighbour)

    return True


if not deduce(BOARD):
    assert False, "Inconsistent initial board"

print_board(BOARD)
print(get_cost(BOARD))


def powerset(items):
    sz = len(items)
    for subset in chain.from_iterable(combinations(items, subset_size) for subset_size in range(sz + 1)):
        yield frozenset(subset)


CONNECTION_MASKS = {}
for subset in powerset(SHAPES):
    mask = 0
    for s in subset:
        mask |= s
    CONNECTION_MASKS[subset] = mask


def make_graph(board):
    unresolved = {
        pos for pos, possible in board.items()
        if len(possible) > 1
    }

    graph = {pos: [] for pos in unresolved}
    covered = set(unresolved)

    for pos in unresolved:
        cur_shapes = board[pos]
        mask = CONNECTION_MASKS[cur_shapes]

        for neighbour, direction, opposite in NEIGHBOURS[pos]:
            if not mask & direction:
                continue

            if neighbour not in board:
                continue

            current = neighbour
            incoming = opposite

            while current not in unresolved:
                covered.add(current)

                shape = single_shape(board[current])
                outgoing = shape & ~incoming

                for nxt, d, o in NEIGHBOURS[current]:
                    if outgoing & d:
                        current = nxt
                        incoming = o
                        break
                else:
                    raise ValueError("Broken trace")

            graph[pos].append(
                (current, direction, incoming)
            )

    if len(covered) != len(board):
        raise ValueError("Isolated resolved circuit")

    return graph


def connected(board, graph):
    masks = {
        pos: CONNECTION_MASKS[board[pos]]
        for pos in graph
    }

    start = next(iter(graph))
    visited = {start}
    queue = deque([start])

    while queue:
        pos = queue.popleft()
        mask = masks[pos]

        for neighbour, direction, opposite in graph[pos]:
            if not mask & direction:
                continue

            if neighbour in visited:
                continue

            if not masks[neighbour] & opposite:
                continue

            visited.add(neighbour)
            queue.append(neighbour)

    # check if there are no small cycles
    return len(visited) == len(graph)


def deduce_completely(board):
    graph = make_graph(board)

    stack = [board]

    while stack:
        current = stack.pop()

        unresolved = [
            pos for pos in current
            if len(current[pos]) > 1
        ]

        if not unresolved:
            return current

        pos = min(unresolved, key=lambda p: len(current[p]))

        for shape in sorted(current[pos]):
            candidate = current.copy()
            candidate[pos] = frozenset({shape})

            affected = [pos]
            for neighbour, _, _ in NEIGHBOURS[pos]:
                if neighbour not in candidate:
                    continue
                affected.append(neighbour)

            if not deduce(candidate, affected):
                continue
            if not connected(candidate, graph):
                continue

            # candidate was valid - append to partially resolved
            stack.append(candidate)

    assert False, "No valid solution"


final_board = deduce_completely(BOARD)
print(get_cost(final_board))
