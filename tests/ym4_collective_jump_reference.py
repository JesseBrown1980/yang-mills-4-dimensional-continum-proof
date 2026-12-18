"""Synthetic exact projector control; not a production Fourier replay."""
def fold(v):
    return sum(v)

def project(v):
    return [v[0] - fold(v)] + v[1:]

def main():
    for n in (27, 64, 81, 243):
        for i in range(n):
            v = [int(i == j) for j in range(n)]
            p = project(v)
            assert fold(p) == 0
            assert project(p) == p
            assert project([512 * x for x in v]) == [512 * x for x in p]
        print("dimension", n, "basis controls", n, "nullity", n - 1)
if __name__ == "__main__":
    main()
