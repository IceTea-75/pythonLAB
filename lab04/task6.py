import time

sizes = [10_000, 100_000, 1_000_000]
runs = 7

for n in sizes:
    nums = list(range(n))

    loop_times = []
    comp_times = []

    for _ in range(runs):
        start = time.time()
        res1 = []
        for x in nums:
            if x % 2 == 0:
                res1.append(x ** 2)
        loop_times.append(time.time() - start)

        start = time.time()
        res2 = [x ** 2 for x in nums if x % 2 == 0]
        comp_times.append(time.time() - start)

    avg_loop = sum(loop_times) / runs
    avg_comp = sum(comp_times) / runs

    print(f"Размер: {n}")
    print("Цикл (7 запусков):", [round(t, 6) for t in loop_times])
    print(f"Среднее (цикл): {avg_loop:.6f}")
    print("Comprehension (7 запусков):", [round(t, 6) for t in comp_times])
    print(f"Среднее (comprehension): {avg_comp:.6f}")
    print("---------------------------------------")
