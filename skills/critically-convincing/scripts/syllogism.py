"""Check categorical validity by enumerating occupied membership regions."""
import argparse
from itertools import combinations, product

FIGURES = {1: ('MP', 'SM'), 2: ('PM', 'SM'), 3: ('MP', 'MS'), 4: ('PM', 'MS')}
REGIONS = tuple(frozenset(c for c, present in zip('SMP', bits) if present)
                for bits in product((False, True), repeat=3))


def holds(letter, terms, people):
    x, y = terms
    if letter in ('A', 'O'):
        witness = any(x in person and y not in person for person in people)
        return witness if letter == 'O' else not witness
    overlap = any(x in person and y in person for person in people)
    return overlap if letter == 'I' else not overlap


def counterexample(mood, figure, exists=()):
    major, minor = FIGURES[figure]
    for size in range(1, len(REGIONS) + 1):
        for people in combinations(REGIONS, size):
            if any(not any(term in person for person in people) for term in exists):
                continue
            if (holds(mood[0], major, people) and holds(mood[1], minor, people)
                    and not holds(mood[2], 'SP', people)):
                return people
    return None


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('mood', type=str.upper, help='major, minor, conclusion, e.g. EIO')
    parser.add_argument('figure', type=int, choices=FIGURES)
    parser.add_argument('--exists', choices=list('SMP'), nargs='+', default=[])
    args = parser.parse_args()
    if len(args.mood) != 3 or set(args.mood) - set('AEIO'):
        parser.error('Mood must contain exactly three letters from A, E, I, O.')
    print('Required nonempty classes:', ', '.join(args.exists) or 'none')
    witness = counterexample(args.mood, args.figure, args.exists)
    if witness is None:
        print('Valid under these assumptions.')
        return
    print('Invalid. Both premises hold and the conclusion fails in this model:')
    for index, person in enumerate(witness, 1):
        print(f'Individual {index} belongs to:', ', '.join(sorted(person)) or 'none of the classes')


if __name__ == '__main__':
    main()
