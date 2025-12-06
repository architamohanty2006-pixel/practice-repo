def greet_user(name):
    return f"Hello, {name}! Welcome to your first GitHub project."

def add_numbers(a, b):
    return a + b

if __name__ == "__main__":
    user = input("Enter your name: ")
    print(greet_user(user))

    print("\nLet's add two numbers:")
    x = int(input("Enter first number: "))
    y = int(input("Enter second number: "))
    print("Sum =", add_numbers(x, y))
