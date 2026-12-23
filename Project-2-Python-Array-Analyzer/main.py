
# Python Array Analyzer

numbers = [5, -3, 7, -9, 2]

positive_count = 0
negative_sum = 0

maximum = numbers[0]
minimum = numbers[0]

for number in numbers:
    if number > 0:
        positive_count += 1

    if number < 0:
        negative_sum += number

    if number > maximum:
        maximum = number

    if number < minimum:
        minimum = number

print("Numbers:", numbers)
print("Positive numbers:", positive_count)
print("Sum of negative numbers:", negative_sum)
print("Maximum number:", maximum)
print("Minimum number:", minimum)
