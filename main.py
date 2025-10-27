class Calculator:
    def __init__(self, result: float=0.0):
        self.result = result
    def __init__(self):
        self.result: float = 0.0
        print("Calculator initialized. Current result: 0.0")
    def add(self, a: float, b: float) -> float:
        self.result = a + b
        print(f"Operation: {a} + {b} = {self.result}")
        return self.result
    def subtract(self, a: float, b: float) -> float:
        self.result = a - b
        print(f"Operation: {a} - {b} = {self.result}")
        return self.result
    def multiply(self, a: float, b: float) -> float:
        self.result = a * b
        print(f"Operation: {a} * {b} = {self.result}")
        return self.result
    def divide(self, a: float, b: float) -> float:
        if b == 0:
            print("Error: Division by zero is not allowed.")
            return float('nan') # Not a Number to indicate error
        self.result = a / b
        print(f"Operation: {a} / {b} = {self.result}")
        return self.result
    def getResult(self) -> float:
        return self.result
    def clear(self) -> None:
        self.result = 0.0
        print("Calculator state cleared. Result reset to 0.0.")

class CalculatorUI:
    def __init__(self, calculator: Calculator=None, calculator : uses=None):
        self.calculator = calculator
        self.calculator : uses = calculator : uses
    def __init__(self):
        self.calculator: Calculator = Calculator()
        print("CalculatorUI initialized.")
    def start(self) -> None:
        print("Welcome to the Simple Calculator!")
        while True:
            self.showMenu()
            current_result = self.calculator.getResult()
            print(f"Current result: {current_result}")
            choice = input("Enter your choice (1-5, c, q): ").lower().strip()
            if choice == 'q':
                print("Exiting calculator. Goodbye!")
                break
            elif choice == 'c':
                self.calculator.clear()
            elif choice in ['1', '2', '3', '4', '5']:
                self.performCalculation(choice)
            else:
                print("Invalid choice. Please select a valid option from the menu.")
    def showMenu(self) -> None:
        print("\n--- Calculator Menu ---")
        print("1. Add")
        print("2. Subtract")
        print("3. Multiply")
        print("4. Divide")
        print("5. Get Current Result")
        print("c. Clear Calculator")
        print("q. Quit")
        print("-----------------------")
    def getNumberInput(self, prompt: str) -> float:
        while True:
            try:
                value = float(input(prompt))
                return value
            except ValueError:
                print("Invalid input. Please enter a valid number.")
    def performCalculation(self, choice: str) -> None:
        if choice == '5': # Get Current Result
            print(f"The current result is: {self.calculator.getResult()}")
            return
        num1 = self.getNumberInput("Enter the first number: ")
        num2 = self.getNumberInput("Enter the second number: ")
        result: float = float('nan') # Initialize with Not a Number
        if choice == '1': # Add
            result = self.calculator.add(num1, num2)
        elif choice == '2': # Subtract
            result = self.calculator.subtract(num1, num2)
        elif choice == '3': # Multiply
            result = self.calculator.multiply(num1, num2)
        elif choice == '4': # Divide
            result = self.calculator.divide(num1, num2)
        else:
            print("An internal error occurred with operation selection.")
            return
        if not isinstance(result, float) or result == float('nan'):
            print("Calculation could not be completed.")
        else:
            print(f"Operation completed. New current result: {result}")

if __name__ == "__main__":
    calculator = Calculator()
    try:
        calculator_ui = CalculatorUI(calculator)
    except TypeError:
        calculator_ui = CalculatorUI()
    if hasattr(calculator_ui, 'calculator') and getattr(calculator_ui, 'calculator', None) is None:
        setattr(calculator_ui, 'calculator', calculator)
    if hasattr(calculator_ui, 'start') and callable(getattr(calculator_ui, 'start')):
        calculator_ui.start()

