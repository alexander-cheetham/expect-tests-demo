from dataclasses import dataclass, field
from typing import List, Union
from expecttest import Expect

@dataclass
class StackCalculator:
    stack: List[float] = field(default_factory=list)
    history: List[str] = field(default_factory=list)

    def push(self, value: float):
        self.stack.append(value)
        self.history.append(f"PUSH {value}")

    def add(self):
        if len(self.stack) < 2:
            raise ValueError("Not enough operands")
        b = self.stack.pop()
        a = self.stack.pop()
        res = a + b
        self.stack.append(res)
        self.history.append("ADD")

    def multiply(self):
        if len(self.stack) < 2:
            raise ValueError("Not enough operands")
        b = self.stack.pop()
        a = self.stack.pop()
        res = a * b
        self.stack.append(res)
        self.history.append("MUL")

    def __repr__(self):
        return f"Stack: {self.stack}\nHistory: {', '.join(self.history)}"

def test_calculator_state_transitions():
    """
    Demonstrates verifying complex state transitions in a math state machine.
    We verify the state after a sequence of operations.
    """
    calc = StackCalculator()
    
    # Initial state
    Expect("""
    """).assert_expected(str(calc))

    calc.push(5)
    calc.push(3)
    
    # State after pushes
    Expect("""
    """).assert_expected(str(calc))

    calc.add()
    
    # State after add
    Expect("""
    """).assert_expected(str(calc))

    calc.push(2)
    calc.multiply()
    
    # Final state
    Expect("""
    """).assert_expected(str(calc))
