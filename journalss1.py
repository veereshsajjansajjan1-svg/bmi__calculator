import sys

if len(sys.argv) != 4:
    print("Usage: python simple_interest.py <principal> <rate> <time>")
    sys.exit(1)
principal = float(sys.argv[1])
rate = float(sys.argv[2])
time = float(sys.argv[3])

if principal <= 0 or rate <= 0 or time <= 0:
    print("Error: Principal, rate, and time must all be positive values.")
else:
    interest = (principal * rate * time) / 100

    print("\n--- Simple Interest Calculator ---")
    print(f"Principal Amount: Rs.{principal}")
    print(f"Rate of Interest: {rate}%")
    print(f"Time Period: {time} years")
    print(f"Simple Interest: Rs.{interest:.2f}")

    if interest >= 1000:
        print(" Good! The interest earned is significant.")
    else:
        print(" The interest earned is relatively low.")
