def main():

    n, q = map(int, input().split())
    a = list(map(int, input().split()))
    x = [int(input()) for _ in range(q)]

    max_value = max(a)

    cnt = [0 for _ in range(max_value +  1)]
    ps = [0 for _ in range(max_value + 1)]

    for i in range(n):
        cnt[a[i]] = cnt[a[i]] + 1

    for i in range(1, max_value + 1):
        ps[i] = ps[i - 1] + cnt[i]

    for i in x:
        if i > max_value:
            print(ps[max_value])
        else:
            print(ps[i - 1])





if __name__ == "__main__":
    main()