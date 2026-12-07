def multiply_ids(frequency, oper):
    frequency = frequency.copy()
    mul_id = 1

    for i in range(3):
        uid = oper(frequency, key=frequency.get)
        mul_id *= uid
        del frequency[uid]

    return mul_id


frequency = {}

with open("input.txt", "r") as file:
    for line in file:
        num = int(line.strip())

        frequency[num] = frequency.get(num, 0) + 1

print("Part 1:", multiply_ids(frequency, max))
print("Part 2:", multiply_ids(frequency, min))
