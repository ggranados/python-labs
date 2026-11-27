class Greeter:
    def __init__(self, name: str):
        self.name = name

    def say_hello(self) -> str:
        return f"Hello, {self.name}!"


def run() -> None:
    print("Hello from greeter!")
    greeter = Greeter("World")
    print(greeter.say_hello())

if __name__ == "__main__": # This block is executed only if the script is run directly (not imported as a module)
    run()