import sys

if len(sys.argv) > 1:
    numbers = [int(i) for i in sys.argv[1:]]
    print("User provided numbers:")
else:
    numbers = [10, 15, 22, 33, 40, 55]
    print("No input provided — using default numbers:")

even_count = 0
odd_count = 0

for num in numbers:
    if num % 2 == 0:
        even_count += 1
    else:
        odd_count += 1

print("\n----- EVEN & ODD COUNTER -----")
print("Numbers:", numbers)
print("Even Count:", even_count)
print("Odd Count:", odd_count)
