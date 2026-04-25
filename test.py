def add_numbers(*args):
    return (sum(args))
    
def print_everything(**kwargs):
    for key, value in kwargs.items():
        print(key)
        print(value)
        print(f"{key}: {value}")
        print(key + " :" + value)
    return "0"
    
    
print_everything(name="Sparsh", age=26)
    
print(add_numbers(1, 2, 3, 5))

print("hello")