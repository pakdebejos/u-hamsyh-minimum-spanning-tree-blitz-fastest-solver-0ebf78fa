import os


def solve(data):
    nums = list(map(int, data.split()))
    n = nums[0]
    if n == 1:
        return "0"
    if nums[1] < n - 1:
        return "-1"
    # Pack each edge into one int: weight in the high bits, then u, then v
    # (u, v < 50000 < 2**16), so a plain int sort orders by weight.
    edges = [
        (nums[i + 2] << 32) | (nums[i] << 16) | nums[i + 1]
        for i in range(2, len(nums), 3)
    ]
    edges.sort()
    parent = list(range(n))
    size = [1] * n
    total = 0
    taken = 0
    need = n - 1
    for e in edges:
        u = (e >> 16) & 65535
        v = e & 65535
        ru = u
        while parent[ru] != ru:
            parent[ru] = parent[parent[ru]]
            ru = parent[ru]
        rv = v
        while parent[rv] != rv:
            parent[rv] = parent[parent[rv]]
            rv = parent[rv]
        if ru != rv:
            if size[ru] < size[rv]:
                ru, rv = rv, ru
            parent[rv] = ru
            size[ru] += size[rv]
            total += e >> 32
            taken += 1
            if taken == need:
                return str(total)
    return "-1"


def main():
    name = os.listdir("/input")[0]
    with open("/input/" + name, "rb") as f:
        data = f.read()
    out = "/output/" + name[:-3] + ".out" if name.endswith(".in") else "/output/" + name + ".out"
    with open(out, "w") as f:
        f.write(solve(data) + "\n")


if __name__ == "__main__":
    main()
