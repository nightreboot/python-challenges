'''[ ] Day 1, second largest. Find the second largest distinct number without sorting. 
[5,9,9,3] → 5'''

n = [5,9,9,3,6,99,7,100]
last = 0
second_last = 0

for i in range(len(n)):
    if last < n[i]:
        second_last = last
        last = n[i]
    elif n[i] > second_last and n[i] != second_last:
        second_last = n[i]
print(f"The second largest number is {second_last}")




