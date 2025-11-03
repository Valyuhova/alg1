import random

class Stack:
    def __init__(self, size=55):
        self.items = []
        self.size = size

    def is_empty(self):
        return len(self.items) == 0

    def is_full(self):
        return len(self.items) == self.size

    def push(self, item):
        if not self.is_full():
            self.items.append(item)

    def pop(self):
        if not self.is_empty():
            return self.items.pop()
        return None

    def peek(self):
        if not self.is_empty():
            return self.items[-1]
        return None

    def print_stack(self):
        if self.is_empty():
            print("Стек порожній")
        else:
            for i in reversed(self.items):
                print(i, end=' ')
            print()


def main():
    SIZE = 55
    main_stack = Stack(SIZE)
    even_stack = Stack(SIZE)
    odd_stack = Stack(SIZE)

    for i in range(SIZE):
        num = random.randint(1, 1000)
        main_stack.push(num)

    print("Основний стек заповнено.\n")

    while not main_stack.is_empty():
        val = main_stack.pop()
        if val % 2 == 0:
            even_stack.push(val)
        else:
            odd_stack.push(val)

    print("Парні числа:")
    even_stack.print_stack()

    print("\nНепарні числа:")
    odd_stack.print_stack()


if __name__ == "__main__":
    main()