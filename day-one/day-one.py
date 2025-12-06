
with open("day-one\\input.txt", "r") as f:
    lines = [l.strip() for l in f.readlines()]

class Dial(object):
    MAX = 100

    def __init__(self):
        self._pos = 50
        self._zero_count = 0
        self._passed_zero_count = 0

    def rotate(self, dialMove:str):
        direction = dialMove[0]
        count = int(dialMove[1:])
        
        directed_count = count
        if direction == "L":
            directed_count *= -1
        
        unadjusted_pos = (self._pos + directed_count)
        new_pos = unadjusted_pos % self.MAX

        distance_to_zero = (self.MAX - self.pos) if directed_count > 0 else self._pos or self.MAX

        if new_pos == 0:
            self._zero_count += 1
        
        if count >= distance_to_zero:
            cross_count = 1 + (count - distance_to_zero) // self.MAX
            self._passed_zero_count += cross_count

        self._pos = new_pos

    @property
    def pos(self)->int:
        return self._pos
    
    @property
    def zero_count(self)->int:
        return self._zero_count
       
    @property
    def passed_zero_count(self)->int:
        return self._passed_zero_count

d = Dial()

for line in lines:
    d.rotate(line)
    
print("Pos", d.pos)
print("Zero hits",d.zero_count)
print("Any zero", d.passed_zero_count)
