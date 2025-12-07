
with open("day-two\\input.txt") as f:
    string_ranges = [pair.split("-")
              for l in f.readlines()
                  for pair in l.strip().split(",")]
    ranges = [(int(pair[0]), int(pair[1])) for pair in string_ranges]


def digit_count(n:int)->int:
    count = 0
    while n > 0:
        count += 1
        n = n // 10
    return count


def is_id_invalid_pt1(id:int)->bool:
    digits = digit_count(id)
    if digits % 2 != 0:
        return False
    
    midpoint = digits // 2
    
    first, second = divmod(id, 10**midpoint)
    return first == second


def is_id_invalid_pt2(id:int)->bool:
    digits = digit_count(id)
    
    midpoint = digits // 2

    groups = set()
    for exponent in range(1, midpoint + 1):
        valid = False
        groups.clear()
        divisor = 10**exponent
        n = id
        while n > 0:
            n, pattern = divmod(n, divisor)
            if pattern > 0 and digit_count(pattern) != exponent:
                # if we lost precision it's because something like 02 collapsed into 2
                # since we know the number doesn't start with 0, we know it doesn't repeat all the way
                valid = True
                break
            
            groups.add(pattern)
            if len(groups) > 1:
                break

        if not valid and len(groups) == 1:
            return True

    return False


sum = 0
for r in ranges:
    for i in range(r[0], r[1]+1, 1):
        if is_id_invalid_pt1(i):
            sum += i
print(sum)

sum = 0
for r in ranges:
    for i in range(r[0], r[1]+1, 1):
        if is_id_invalid_pt2(i):
            sum += i
print(sum)
