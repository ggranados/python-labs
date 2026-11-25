from app.greetings.greeter import Greeter
from app.greetings.greeter import run as run_greeter #to use the run function from greeter.py without name conflict

'''Python runs instruction from top to bottom. So, if you want to use a function from another module, you need to import it first.'''
print("Starting the application...")

def run() -> None: #return type hinting, it indicates that this function does not return any value, it is used for documentation and type checking purposes.
    greeter = Greeter("World from main.py") #creating an instance of the Greeter class with the name "World from main.py"
    print(greeter.say_hello()) #calling the say_hello method of the Greeter class and printing the returned string to the console.

    run_greeter() #calling the run function from greeter.py, which prints "Hello from greeter!" and then creates a Greeter instance and prints its greeting.

if __name__ == "__main__": # This block is executed only if the script is run directly (not imported as a module)
    run()