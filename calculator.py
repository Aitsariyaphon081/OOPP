class CalcNumber:
    """Class representing a number with arithmetic operations"""
    
    def __init__(self, value):
        """Initialize with a numeric value"""
        self.value = float(value)
    
    def add(self, num):
        """Add another CalcNumber and return result"""
        return CalcNumber(self.value + num.value)
    
    def subtract(self, num):
        """Subtract another CalcNumber and return result"""
        return CalcNumber(self.value - num.value)
    
    def multiply(self, num):
        """Multiply by another CalcNumber and return result"""
        return CalcNumber(self.value * num.value)
    
    def divide(self, num):
        """Divide by another CalcNumber and return result"""
        if num.value == 0:
            raise ValueError("Cannot divide by zero")
        return CalcNumber(self.value / num.value)
    
    def modulo(self, num):
        """Get modulo of another CalcNumber and return result"""
        if num.value == 0:
            raise ValueError("Cannot modulo by zero")
        return CalcNumber(self.value % num.value)
    
    def get_value(self):
        """Return the numeric value"""
        return self.value
    
    def __str__(self):
        """String representation"""
        return str(self.value)


class CalculatorEngine:
    """Calculator engine for performing calculations"""
    
    def __init__(self):
        """Initialize calculator engine"""
        self.first_number = None
        self.operator = None
        self.second_number = None
    
    def set_first_number(self, num):
        """Set the first operand"""
        self.first_number = CalcNumber(num)
    
    def set_second_number(self, num):
        """Set the second operand"""
        self.second_number = CalcNumber(num)
    
    def set_operator(self, op):
        """Set the operation (+, -, *, /, %)"""
        self.operator = op
    
    def calculate(self):
        """Perform the calculation"""
        if self.first_number is None or self.second_number is None or self.operator is None:
            raise ValueError("Invalid calculation")
        
        if self.operator == '+':
            result = self.first_number.add(self.second_number)
        elif self.operator == '-':
            result = self.first_number.subtract(self.second_number)
        elif self.operator == '*':
            result = self.first_number.multiply(self.second_number)
        elif self.operator == '/':
            result = self.first_number.divide(self.second_number)
        elif self.operator == '%':
            result = self.first_number.modulo(self.second_number)
        else:
            raise ValueError("Unknown operator")
        
        return result.get_value()
    
    def get_result(self):
        """Get the result with proper precision"""
        result = self.calculate()
        return round(result, 10)
    
    def reset(self):
        """Reset the calculator engine"""
        self.first_number = None
        self.operator = None
        self.second_number = None


class Calculator:
    """Main Calculator class for user interface"""
    
    def __init__(self):
        """Initialize the calculator"""
        self.engine = CalculatorEngine()
        self.input = ''
        self.history = []
    
    def append_number(self, num):
        """Append a number to the input"""
        if num == '.' and '.' in self.input:
            return
        self.input += str(num)
        return self.input
    
    def append_operator(self, op):
        """Append an operator and process"""
        if self.input == '':
            return self.input
        
        if self.engine.first_number is None:
            self.engine.set_first_number(self.input)
        elif self.engine.operator is not None and self.input != '':
            result = self.engine.get_result()
            self.engine.reset()
            self.engine.set_first_number(result)
            self.input = ''
        
        self.engine.set_operator(op)
        self.input = ''
        return self.input
    
    def calculate(self):
        """Calculate and return result"""
        if self.input == '' or self.engine.operator is None:
            return self.input
        
        self.engine.set_second_number(self.input)
        result = self.engine.get_result()
        
        # Add to history
        calculation = f"{self.engine.first_number.get_value()} {self.engine.operator} {self.engine.second_number.get_value()} = {result}"
        self.add_to_history(calculation)
        
        self.engine.reset()
        self.input = str(result)
        return self.input
    
    def delete_last_char(self):
        """Delete the last character from input"""
        self.input = self.input[:-1]
        return self.input
    
    def clear(self):
        """Clear everything"""
        self.input = ''
        self.engine.reset()
        return self.input
    
    def add_to_history(self, calculation):
        """Add calculation to history"""
        self.history.insert(0, calculation)
        if len(self.history) > 10:
            self.history.pop()
    
    def get_history(self):
        """Get the calculation history"""
        return self.history


if __name__ == "__main__":
    # Example usage
    calc = Calculator()
    
    # Test: 10 + 5
    calc.append_number('1')
    calc.append_number('0')
    calc.append_operator('+')
    calc.append_number('5')
    result = calc.calculate()
    print(f"10 + 5 = {result}")
    print(f"History: {calc.get_history()}")
    
    # Test: 20 * 3
    calc.append_number('2')
    calc.append_number('0')
    calc.append_operator('*')
    calc.append_number('3')
    result = calc.calculate()
    print(f"20 * 3 = {result}")
    print(f"History: {calc.get_history()}")
