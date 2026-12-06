from pathlib import Path
from more_itertools import chunked


# part_1
def get_sum_of_all_invalid_product_ids() -> int:
    all_pidr = get_product_id_ranges()

    invalid_pid = list()

    for start, end in all_pidr:
        for pid in range(start, end + 1):
            product_id = str(pid)
            length = len(product_id)

            if length % 2 != 0:
                continue

            if product_id[:length//2] == product_id[length//2:]:
                invalid_pid.append(int(product_id))

    return sum(invalid_pid)


# part_2
def get_sum_of_all_invalid_product_ids_2() -> int:
    all_pidr = get_product_id_ranges()

    invalid_pid = list()

    for start, end in all_pidr:
        for pid in range(start, end + 1):
            product_id = str(pid)
            length = len(product_id)

            for size in custom_divisors(length):
                equal_parts = ["".join(chunk) for chunk in chunked(product_id, size)]
                for i in range(1, len(equal_parts)):
                    if equal_parts[i-1] != equal_parts[i]:
                        break
                else:
                    invalid_pid.append(pid)
                    break

    return sum(invalid_pid)


divisors_cache = {}


def custom_divisors(number) -> tuple[int]:

    if number in divisors_cache:
        return divisors_cache[number]

    divisor = []

    for i in range(1, number//2 + 1):
        if number % i == 0:
            divisor.append(i)
    divisors_cache[number] = divisor
    return divisor


def get_product_id_ranges() -> list[tuple[int]]:
    day_input = get_day_input()[0]
    all_pidr = day_input.split(',')
    return [(int(el) for el in pidr.split('-')) for pidr in all_pidr]


def get_day_input() -> list[str]:
    current_dir = Path(__file__).parent
    input_filepath = current_dir / '../../inputs/2025/day_2.txt'
    with open(input_filepath) as f:
        data = f.readlines()
    return data


if __name__ == "__main__":

    # print(get_sum_of_all_invalid_product_ids())
    print(get_sum_of_all_invalid_product_ids_2())
