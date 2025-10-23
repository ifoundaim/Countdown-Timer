#!/usr/bin/env python3
"""
Loop Function Demonstrations
This file demonstrates various types of loops in Python.
"""

def demonstrate_loops():
    """Demonstrates different types of loops with examples."""
    
    print("=== LOOP DEMONSTRATIONS ===\n")
    
    # 1. For loop with range
    print("1. For loop with range(5):")
    for i in range(5):
        print(f"  Iteration {i}")
    
    print("\n" + "="*40 + "\n")
    
    # 2. For loop with a list
    print("2. For loop with a list:")
    fruits = ["apple", "banana", "cherry", "date"]
    for fruit in fruits:
        print(f"  I like {fruit}")
    
    print("\n" + "="*40 + "\n")
    
    # 3. While loop
    print("3. While loop (countdown from 3):")
    count = 3
    while count > 0:
        print(f"  Count: {count}")
        count -= 1
    print("  Blast off!")
    
    print("\n" + "="*40 + "\n")
    
    # 4. Nested loops
    print("4. Nested loops (multiplication table):")
    for i in range(1, 4):
        for j in range(1, 4):
            result = i * j
            print(f"  {i} x {j} = {result}")
    
    print("\n" + "="*40 + "\n")
    
    # 5. Loop with break and continue
    print("5. Loop with break and continue:")
    for num in range(1, 11):
        if num == 3:
            print(f"  Skipping {num} (continue)")
            continue
        if num == 8:
            print(f"  Breaking at {num}")
            break
        print(f"  Processing {num}")
    
    print("\n" + "="*40 + "\n")
    
    # 6. Loop with enumerate
    print("6. Loop with enumerate:")
    colors = ["red", "green", "blue"]
    for index, color in enumerate(colors):
        print(f"  Index {index}: {color}")
    
    print("\n" + "="*40 + "\n")
    
    # 7. Loop with zip
    print("7. Loop with zip (combining two lists):")
    names = ["Alice", "Bob", "Charlie"]
    ages = [25, 30, 35]
    for name, age in zip(names, ages):
        print(f"  {name} is {age} years old")

def countdown_timer(seconds):
    """A practical loop example: countdown timer."""
    print(f"\n=== COUNTDOWN TIMER ({seconds} seconds) ===")
    for i in range(seconds, 0, -1):
        print(f"  {i}...")
        import time
        time.sleep(1)  # Wait 1 second
    print("  Time's up! 🎉")

if __name__ == "__main__":
    # Run the demonstrations
    demonstrate_loops()
    
    # Run countdown timer (uncomment to use)
    # countdown_timer(5)
