#!/usr/bin/env python3
"""
Number Swapping Program
Swap three numbers using various operators and techniques
Demonstrates: Arithmetic Operators, Assignment, Tuples, Functions
"""

def display_banner():
    """Display program header"""
    print("=" * 60)
    print("🔢 NUMBER SWAPPING PROGRAM")
    print("Operators & Data Types Demo")
    print("=" * 60)

def get_numbers() -> tuple:
    """Get three numbers from user with validation"""
    print("\n📥 ENTER THREE NUMBERS:")
    print("-" * 25)
    
    while True:
        try:
            num1 = float(input("Enter First Number (a): "))
            num2 = float(input("Enter Second Number (b): "))
            num3 = float(input("Enter Third Number (c): "))
            return num1, num2, num3
        except ValueError:
            print("❌ Please enter valid numbers!")

def method_1_temp_variable(a: float, b: float, c: float) -> tuple:
    """Method 1: Using Temporary Variables (Classic)"""
    print("\n🔄 METHOD 1: TEMPORARY VARIABLES")
    print(f"Before: a={a}, b={b}, c={c}")
    
    temp1 = a
    temp2 = b
    a = c
    b = temp1
    c = temp2
    
    print(f"After:  a={a}, b={b}, c={c}")
    return a, b, c

def method_2_arithmetic(a: float, b: float, c: float) -> tuple:
    """Method 2: Arithmetic Operators (+, -)"""
    print("\n🔢 METHOD 2: ARITHMETIC OPERATORS")
    print(f"Before: a={a}, b={b}, c={c}")
    
    a = a + b + c
    b = a - b - c
    c = a - c - b
    a = a - b - c
    
    print(f"After:  a={a}, b={b}, c={c}")
    return a, b, c

def method_3_tuple_unpacking(a: float, b: float, c: float) -> tuple:
    """Method 3: Pythonic Tuple Unpacking (Best!)"""
    print("\n🐍 METHOD 3: TUPLE UNPACKING (Pythonic)")
    print(f"Before: a={a}, b={b}, c={c}")
    
    a, b, c = c, a, b  # Magic! One line swap
    
    print(f"After:  a={a}, b={b}, c={c}")
    return a, b, c

def method_4_function_swap(a: float, b: float, c: float) -> tuple:
    """Method 4: Function with Multiple Returns"""
    print("\n⚙️  METHOD 4: FUNCTION SWAP")
    print(f"Before: a={a}, b={b}, c={c}")
    
    def swap_three(x, y, z):
        return z, x, y
    
    a, b, c = swap_three(a, b, c)
    
    print(f"After:  a={a}, b={b}, c={c}")
    return a, b, c

def method_5_xor_bitwise(a: int, b: int, c: int) -> tuple:
    """Method 5: Bitwise XOR (Integers Only)"""
    print("\n🔢 METHOD 5: BITWISE XOR (Integers)")
    print(f"Before: a={a}, b={b}, c={c}")
    
    # XOR swap for integers
    a ^= b ^ c
    b ^= a ^ c
    c ^= a ^ b
    b ^= a ^ c
    a ^= b ^ c
    
    print(f"After:  a={a}, b={b}, c={c}")
    return a, b, c

def advanced_demo():
    """Advanced demo with data type exploration"""
    print("\n" + "="*60)
    print("🎓 ADVANCED DEMO: DATA TYPES & OPERATORS")
    print("="*60)
    
    # Test different data types
    test_cases = [
        ("Integers", 10, 20, 30),
        ("Floats", 1.5, 2.5, 3.5),
        ("Mixed", 1, 2.5, "3"),  # Will show type error
    ]
    
    for name, a, b, c in test_cases[:2]:  # Skip mixed for demo
        print(f"\n{name} Test:")
        print(f"Types: {type(a).__name__}, {type(b).__name__}, {type(c).__name__}")
        result = method_3_tuple_unpacking(a, b, c)
        print(f"Success: {result}")

def interactive_menu():
    """Interactive menu for repeated swapping"""
    while True:
        print("\n🍕 CHOOSE SWAPPING METHOD:")
        print("1️⃣  Method 1: Temp Variables")
        print("2️⃣  Method 2: Arithmetic")
        print("3️⃣  Method 3: Tuple (Recommended)")
        print("4️⃣  Method 4: Function")
        print("5️⃣  Method 5: XOR (Integers)")
        print("6️⃣  🎓 Advanced Demo")
        print("0️⃣  ❌ Exit")
        
        choice = input("\nEnter choice (0-6): ").strip()
        
        if choice == '0':
            print("👋 Goodbye!")
            break
        elif choice == '6':
            advanced_demo()
        else:
            nums = get_numbers()
            if len(nums) == 3:
                a, b, c = nums
                methods = {
                    '1': method_1_temp_variable,
                    '2': method_2_arithmetic,
                    '3': method_3_tuple_unpacking,
                    '4': method_4_function_swap,
                    '5': lambda x,y,z: method_5_xor_bitwise(int(x),int(y),int(z))
                }
                if choice in methods:
                    methods[choice](a, b, c)

def main():
    """Main program execution"""
    display_banner()
    
    # Quick demo first
    print("\n⚡ QUICK DEMO (a=10, b=20, c=30)")
    method_3_tuple_unpacking(10, 20, 30)
    
    # Interactive mode
    interactive_menu()

if __name__ == "__main__":
    main()