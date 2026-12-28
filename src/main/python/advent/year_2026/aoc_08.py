import math


def decode_password(seed: str, password_start: int, password_length: int) -> str:
    n = int(math.sqrt(password_start * 2))
    password = seed

    i = 0
    while i < n * 2:
        inc = password[i : 2 * i + 1][::-1]
        password += inc
        # print(
        #     len(inc),
        #     inc,
        #     [j for j in range(len(password)) if password.startswith("41244132", j)],
        # )
        i += 1

    return password[password_start - 1 : password_start + password_length - 1]


def solve():
    assert (
        decode_password(seed="abcde", password_start=60, password_length=8)
        == "dceacbed"
    )
    res = decode_password("rhkgtncq", password_start=1320, password_length=16)
    print(res)

    assert (
        decode_password(seed="abcde", password_start=8391, password_length=8)
        == "edebcaac"
    )
    # res = decode_password(
    #     "rhkgtncq", password_start=100000000000000 + 1320, password_length=16
    # )
    # print(res)


if __name__ == "__main__":
    solve()
