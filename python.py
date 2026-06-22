start = int(input("Enter starting number: "))
end = int(input("Enter ending number: "))

squares = []
even_squares = []
odd_squares = []

for num in range(start, end + 1):
    square = num ** 2
    squares.append(square)

    if square % 2 == 0:
        even_squares.append(square)
    else:
        odd_squares.append(square)

print("Square Values:", squares)
print("Even Squares:", even_squares)
print("Odd Squares:", odd_squares)