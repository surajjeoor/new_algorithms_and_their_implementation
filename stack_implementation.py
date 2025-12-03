class Stack:
    def __init__(self):
        self.items = []

    def is_empty(self):
        return len(self.items) == 0

    def push(self, item):
        self.items.append(item)

    def pop(self):
        if self.is_empty():
            raise IndexError("pop from empty stack")
        return self.items.pop()

    def peek(self):
        if self.is_empty():
            raise IndexError("peek from empty stack")
        return self.items[-1]

    def size(self):
        return len(self.items)

    def clear(self):
        self.items = []


# Function to reverse the the string
def reverse_string(s):
    stack = Stack()
    for char in s:
        stack.push(char)
    
    reversed_str = ''
    while not stack.is_empty():
        reversed_str += stack.pop()
    
    return reversed_str

# Example usage
if __name__ == "__main__":
    my_stack = Stack()
    my_stack.push(1)
    my_stack.push(2)
    my_stack.push(3)
    print("Top item is:", my_stack.peek())  # Output: Top item is: 3
    print("Stack size is:", my_stack.size())  # Output: Stack size is: 3
    print("Popped item is:", my_stack.pop())  # Output: Popped item is: 3
    print("Is stack empty?", my_stack.is_empty())  # Output: Is stack empty? False

    test_string = "Hello, World!"
    print("Original string:", test_string)
    print("Reversed string:", reverse_string(test_string))  # Output: !dlroW ,olleH