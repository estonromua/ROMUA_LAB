# ============================
# PART 1: ARITHMETIC OPERATORS
# ============================

# Task 1: Basic Calculator
print("=== Task 1: Basic Calculator ===")
a = 10
b = 4
print(f"a = {a}, b = {b}")
print("Addition:", a + b)
print("Subtraction:", a - b)
print("Multiplication:", a * b)
print("Floating Division:", a / b)
print("Integer Division:", a // b)
print("Modulus:", a % b)
print("Exponentiation:", a ** b)
print()

# Task 2: Order of Operations
print("=== Task 2: Order of Operations ===")
result1 = 5 + 3 * 2 ** 2
result2 = (5 + 3) * 2 ** 2
result3 = 10 % 3 + 5 * 2
print(result1)
print(result2)
print(result3)
print()

# Task 3: Unit Conversion
print("=== Task 3: Unit Conversion ===")
inches = int(input("Enter inches: "))
feet = inches // 12
remaining = inches % 12
print(f"{inches} inches = {feet} feet and {remaining} inches")
print()

# ============================
# PART 2: LOGICAL OPERATORS
# ============================

# Task 4: Movie Ticket Price
print("=== Task 4: Movie Ticket Price ===")
age = int(input("Enter age: "))
is_student = input("Student? (True/False): ").capitalize() == "True"
price = 12

if age <= 12:
    price -= 3
elif age >= 65:
    price -= 4
elif is_student:
    price -= 2

print("Ticket price: $", price)
print()

# Task 5: Login System
print("=== Task 5: Login System ===")
user = "alice"
pwd = "wonderland"
code = "123456"
is_2fa = True

u = input("Username: ")
p = input("Password: ")
y = input("2FA enabled? (y/n): ")

if y == "y":
    c = input("Enter 2FA code: ")
else:
    c = ""

if u == user and p == pwd and (not is_2fa or c == code):
    print("Login successful!")
else:
    print("Login failed!")
print()

# ============================
# BONUS: SHIPPING COST
# ============================
print("=== BONUS: Shipping Cost Calculator ===")
weight = float(input("Enter total weight (lbs): "))
destination = input("Destination (domestic/international): ").lower()
membership = input("Membership (standard/premium): ").lower()

base_cost = 10
extra_cost = 5 if weight > 20 else 0
total_cost = base_cost + extra_cost

if membership == "premium":
    # Premium members: no international fee, 20% discount
    discount = 0.20
    final_cost = total_cost * (1 - discount)
    details = f"Base ${base_cost} + Overweight ${extra_cost}, Premium 20% discount applied, International fee waived."
else:
    # Standard members
    if destination == "international":
        total_cost *= 2  # Double cost for international
    final_cost = total_cost
    details = f"Base ${base_cost} + Overweight ${extra_cost}, Destination: {destination}."

print(f"Final Shipping Cost: ${final_cost:.2f}")
print(f"(Details: {details})")