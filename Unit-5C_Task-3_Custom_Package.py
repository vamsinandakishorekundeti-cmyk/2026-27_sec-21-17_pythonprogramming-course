mypackage/
  __init__.py
  greetings.py
  calc.py
def hello(name):
    return f"Hello,
{name}"def add(a, b):
    return a + b
# Example solution: custom package with multiple modules
from mypackage.greetings import hello
from mypackage.calc import add

print(hello("Anu"))
print("Sum:", add(2, 3))