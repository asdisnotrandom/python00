def helper_count(days, i):
    if (i <= days):
        print(f"Day {i}")
        i = i + 1
        return helper_count(days, i)


def ft_count_harvest_recursive():
    days = int(input("Days until harvest: "))
    helper_count(days, 1)
    print("Harvest time!")
