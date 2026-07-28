print("**********************************")
print("WELCOME TO INVENTORY LIST ANALYZER")
print("**********************************")
print()

items = []
qty_list = []
category_set = set()


ch = "y"
print()
print()

while ch == "y":

    name = input("Enter Item Name : ").strip().lower()
    category = input("Enter Category : ").strip().lower()
    qty = int(input("Enter Quantity : "))

    items.append([name, category, qty])
    qty_list.append(qty)
    category_set.add(category)

    ch = input("Add More Items? (y/n) : ").lower()
    print()
    
print()
print()
print("*******************************")
print("******* INVENTORY SUMMARY *****")
print("*******************************")
print()
print()

print("Total Items :", len(items))
print("Total Quantity :", sum(qty_list))
print("Average Quantity :", sum(qty_list) / len(qty_list))
print("Highest Quantity :", max(qty_list))
print("Lowest Quantity :", min(qty_list))

print("\nMost Stocked Item")
for i in items:
    if i[2] == max(qty_list):
        print(i[0], "-", i[2])

print("\nLeast Stocked Item")
for i in items:
    if i[2] == min(qty_list):
        print(i[0], "-", i[2])

print("\nUnique Categories")
for i in category_set:
    print(i)

print("\nSearch Item")

search = input("Enter Item Name : ").lower()

found = False

for i in items:
    if search in i[0]:
        print("Item Found")
        print("Name :", i[0])
        print("Category :", i[1])
        print("Quantity :", i[2])
        found = True

if found == False:
    print("Item Not Found")



for i in range(len(items)):
    for j in range(i + 1, len(items)):
        if items[i][2] < items[j][2]:
            temp = items[i]
            items[i] = items[j]
            items[j] = temp

print("\nItems Sorted By Quantity")
print()
print()


for i in items:
    print(i[0], "-", i[2])

print("\nCategories in Alphabetical Order")

cat_list = list(category_set)
cat_list.sort()

for i in cat_list:
    print(i)

print("\nThank You")
