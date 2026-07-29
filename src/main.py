# main.py

from utils import square, is_even, celsius_to_fahrenheit, greet

def main():
    name = input("Enter your name: ")
    print(greet(name))
    
    try:
        user_input = float(input("\nEnter a number: "))
        
        # Calculate results
        sq_result = square(user_input)
        even_status = "even" if is_even(user_input) else "odd"
        f_temp = celsius_to_fahrenheit(user_input)
        
        # Display output
        print(f"\nResults for {user_input}:")
        print(f"- Square: {sq_result}")
        print(f"- Parity: The number is {even_status}.")
        print(f"- Fahrenheit equivalent (if {user_input}°C): {f_temp:.2f}°F")
        
    except ValueError:
        print("Invalid input. Please enter a valid number.")

if __name__ == "__main__":
    main()