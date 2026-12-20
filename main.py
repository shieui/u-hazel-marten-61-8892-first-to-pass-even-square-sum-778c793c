"""Sum the squares of the even integers in one test line.

Grader contract: the single test file is /input/<id>.in and the answer
goes to /output/<id>.out with the same <id>. Standard input is closed
and standard output is not read. MAKEFUN_INPUT_DIR / MAKEFUN_OUTPUT_DIR
override those directories for local testing only.

Integers may have up to 1,000 digits and there may be 500,000 of them,
so parity is read from each token's last digit and only even tokens are
converted with int() and squared, using exact integer arithmetic.
"""

import os


def even_square_sum(data: bytes) -> int:
    total = 0
    squares: dict[bytes, int] = {}
    for token in data.split():
        # The last byte is the final decimal digit; even digits are
        # 0, 2, 4, 6, 8, whose byte values are all even too.
        if token[-1] & 1 == 0:
            square = squares.get(token)
            if square is None:
                value = int(token)
                square = value * value
                # Cache only modest tokens: a line of distinct huge
                # integers would otherwise hold every square in memory.
                if len(token) <= 64:
                    squares[token] = square
            total += square
    return total


def main() -> None:
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    names = [name for name in os.listdir(input_dir) if name.endswith(".in")]
    names.sort()
    if not os.path.isdir(output_dir):
        os.makedirs(output_dir)
        os.chmod(output_dir, 0o755)
    for name in names:
        with open(os.path.join(input_dir, name), "rb") as handle:
            data = handle.read()
        answer = str(even_square_sum(data)) + "\n"
        target = os.path.join(output_dir, name[:-3] + ".out")
        with open(target, "w", encoding="ascii", newline="\n") as handle:
            handle.write(answer)
        os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
