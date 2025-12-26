with open("input.txt", "r") as f:
    data = f.read().split()

num = 50
count = 0
for rotation in data:
    diff = 0
    diff = int(rotation[1:]) // 100
    if rotation[0] == 'L':
        if num != 0:
            diff += (int(rotation[1:]) % 100) > num
        num = num - int(rotation[1:])
    else:
        if num != 0:
            diff += (int(rotation[1:]) % 100) > (100 - num)
        num = num + int(rotation[1:])
    if num < 0 or num > 99:
        num = num % 100
    count += diff
    if num == 0:
        count += 1
print(count)
