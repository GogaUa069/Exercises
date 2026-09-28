from random import randint, choice


class Ship:
    def __init__(self, length, tp=1, x=None, y=None):
        self._length = length
        self._tp = tp
        self._x = x
        self._y = y
        self._is_move = True
        self._cells = [1] * self._length

    def __getitem__(self, item):
        return self._cells[item]

    def __setitem__(self, key, value):
        self._cells[key] = value

    def set_start_coords(self, x, y):
        self._x = x
        self._y = y

    def get_start_coords(self):
        return self._x, self._y

    def move(self, go):
        if self._is_move:
            if self._tp == 1:
                self._x += go
            if self._tp == 2:
                self._y += go

    def is_collide(self, ship):
        x, y = self._x, self._y
        collisions = lambda summ: [x-1==ship._x+summ, x==ship._x+summ, x+1==ship._x+summ, y-1==ship._y+summ, y==ship._y+summ, y+1==ship._y+summ].count(True)

        for _ in range(self._length):
            for summ in range(ship._length):
                if collisions(summ) >= 2:
                    return True

            if self._tp == 1:
                x += 1
            else:
                y += 1

        return False

    def is_out_pole(self, size):
        if self._tp == 1:
            return True if self._x < 0 or self._x + self._length > size or self._y < 0 or self._y > size else False
        else:
            return True if self._x < 0 or self._x > size or self._y < 0 or self._y + self._length > size else False


class GamePole:
    def __init__(self, size=10):
        self._size = size
        self._ships = list()
        self.pole = [[0]*self._size]*self._size
        self.__set_direction = lambda: randint(1, 2)

    def init(self):
        for amount in range(1, 5):
            ships = list()
            for _ in range(amount):
                ship = Ship(length=5 - amount, tp=self.__set_direction())
                ships.append(ship)
            self._ships.extend(ships)
        self.__set_positions()

    def __set_positions(self):
        for ship in self._ships:
            while True:
                flag = True
                x, y = randint(0, self._size-1), randint(0, self._size-1)
                ship._x, ship._y = x, y
                for another_ship in self._ships:
                    if another_ship == ship or another_ship._x is None:
                        continue
                    if ship.is_collide(another_ship):
                        flag = False

                if ship.is_out_pole(self._size):
                    flag = False

                if flag:
                    break

    def get_ships(self):
        return self._ships

    def move_ships(self):
        for ship in self._ships:
            flag = True
            direction = choice((-1, 1))

            if ship._tp == 1:
                ship._x += direction
            else:
                ship._y += direction

            for another_ship in self._ships:
                if another_ship == ship:
                    continue
                if ship.is_collide(another_ship):
                    flag = False

            if ship.is_out_pole(self._size):
                flag = False

            if not flag:
                if ship._tp == 1:
                    ship._x -= direction
                else:
                    ship._y -= direction

    def update_pole(self):
        for ship in self._ships:
            if ship._tp == 1:
                for pos in range(ship._length):
                    self.pole[ship._y][ship._x+pos] = ship._cells[pos]
            else:
                for pos in range(ship._length):
                    self.pole[ship._y+pos][ship._x] = ship._cells[pos]

    def show(self):
        self.update_pole()
        for row in self.pole:
            print(*row)

    def get_pole(self):
        return tuple(tuple(row) for row in self.pole)


SIZE_GAME_POLE = 10

pole = GamePole(SIZE_GAME_POLE)
pole.init()

pole.show()
pole.move_ships()
print()
pole.show()
