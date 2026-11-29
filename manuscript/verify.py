from itertools import combinations, permutations, product
from math import comb
from pathlib import Path
import re


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def rectangle_free(rows):
    return all((first & second).bit_count() <= 1
               for first, second in combinations(rows, 2))


def exhaustive_orders():
    sizes = []
    for order in range(1, 5):
        count = diagonal_max = unrestricted_max = 0
        diagonal_weights_at_six = set()
        columns = tuple(range(order))
        transversals = tuple(permutations(columns))
        full = (1 << order) - 1
        for rows in product(range(1 << order), repeat=order):
            if not rectangle_free(rows):
                continue
            count += 1
            weight = sum(row.bit_count() for row in rows)
            unrestricted_max = max(unrestricted_max, weight)
            if all(not rows[index] & (1 << index) for index in columns):
                diagonal_max = max(diagonal_max, weight)
            if order == 3 and weight == 6:
                diagonal_weights_at_six.add(sum(bool(row & (1 << index))
                                                for index, row in enumerate(rows)))
            full_line = full in rows or any(all(row & (1 << column) for row in rows)
                                            for column in columns)
            zero_transversal = any(all(not row & (1 << column)
                                       for row, column in zip(rows, matching))
                                   for matching in transversals)
            require(zero_transversal != full_line, (order, rows))
        sizes.append((diagonal_max, unrestricted_max))
        print(f'Order {order}: {count} rectangle-free matrices of {1 << (order * order)}; '
              f'(d,z)=({diagonal_max},{unrestricted_max}); zero-transversal criterion holds.')
        if order == 3:
            require(diagonal_weights_at_six == {0, 2, 3}, diagonal_weights_at_six)
            print('Order-three extremizers: diagonal weights 0, 2 and 3.')
    require(sizes == [(0, 1), (2, 3), (6, 6), (9, 9)], sizes)


def exhaustive_rectangles():
    for height, width, expected_max in [(2, 3, 4), (2, 4, 5), (2, 5, 6),
                                        (3, 4, 7), (3, 5, 8)]:
        full = (1 << width) - 1
        transversals = tuple(permutations(range(width), height))
        diagonal_max = unrestricted_max = max_without_transversal = 0
        for rows in product(range(1 << width), repeat=height):
            if not rectangle_free(rows):
                continue
            weight = sum(row.bit_count() for row in rows)
            unrestricted_max = max(unrestricted_max, weight)
            if all(not row & (1 << index) for index, row in enumerate(rows)):
                diagonal_max = max(diagonal_max, weight)
            zero_transversal = any(all(not row & (1 << column)
                                       for row, column in zip(rows, matching))
                                   for matching in transversals)
            require(zero_transversal == (full not in rows), (height, width, rows))
            if not zero_transversal:
                max_without_transversal = max(max_without_transversal, weight)
        require(diagonal_max == unrestricted_max == expected_max, (height, width))
        require(max_without_transversal == height + width - 1, (height, width))
        print(f'{height} by {width}: both maxima {expected_max}; largest weight '
              f'without a zero transversal {max_without_transversal}.')


def knuth_example():
    source = Path(__file__).with_name('note.tex').read_text(encoding='utf-8')
    rows = re.findall(r'(?<![0-9])[01]{8}(?![0-9])', source)
    require(len(rows) == 8, rows)
    require(rectangle_free([int(row, 2) for row in rows]), rows)
    require(sum(row.count('1') for row in rows) == 24, rows)
    witnesses = re.findall(r'\$([0-8])\$: \\texttt\{([1-8]{8})\}', source)
    require([int(weight) for weight, _ in witnesses] == list(range(9)), witnesses)
    for weight, columns in witnesses:
        require(set(columns) == set('12345678'), columns)
        require(sum(row[int(column)-1] == '1' for row, column in zip(rows, columns))
                == int(weight), (weight, columns))
    require(max(weight + 14 + comb(8-weight, 2) for weight in range(4, 9)) == 24,
            'Order-eight upper bound')
    print('Order eight: Knuth matrix is rectangle-free with 24 ones; '
          'all nine diagonal-weight witnesses and the five upper-bound cases agree.')


if __name__ == '__main__':
    exhaustive_orders()
    exhaustive_rectangles()
    knuth_example()
