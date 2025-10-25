 #Shopping List Program 

#Code written by Mattia A. 

  

  

ShoppingList = list() 

ItemName = str() 

ItemPrice = float() 

ItemQuantity = int() 

ItemTotal = float() 

ListLength = int() 

ItemTotal = float() 

SearchItem = str() 

TotalCost = float() 

#Variables ^^^ 

  

  

  

  

  

print ("Welcome to Tosco Extra") 

#Welcoming user ^^^ 

  

  

  

while (ListLength < 1): 

    ListLength = int(input("How many items do you want on your list?")) 

#Asking user how many items theywwant in the list (with validation) ^^^ 

  

  

  

for x in range (0,ListLength,1): 

#looping for the amount of items requested in the list ^^^  

    ShoppingList.append([]) 

  

    while (len(ItemName) < 3): 

        ItemName = str(input("Enter item name.")) 

     

    while (ItemPrice < 0.50) or (ItemPrice > 100.00): 

        ItemPrice = float(input("Enter item price.")) 

         

    while (ItemQuantity < 1) or (ItemQuantity > 40): 

        ItemQuantity = int(input("How many of this item do you want?.")) 

#getting user input for item, price and quantity (with validation) ^^^ 

     

    ShoppingList[x].insert(0,ItemName) 

    ShoppingList[x].insert(1,ItemPrice) 

    ShoppingList[x].insert(2,ItemQuantity) 

    ItemTotal = (ItemPrice * ItemQuantity) 

    ShoppingList[x].insert(3,ItemTotal) 

#Inserting inputs into an array ^^^ 

  

  

  

  

    ItemName = ("") 

    ItemPrice = (0) 

    ItemQuantity = (0) 

#Setting the variables back to blank for the validation to work ^^^ 

  

print ("There are:" , (ListLength) , "Item(s) in this list") 

#Printing number of items in the list ^^^ 

print ("") 

  

  

for x in range (0 , len(ShoppingList)): 

    print (("Item Name:") , (ShoppingList[x][0])) 

    print (("Item Price:") , (ShoppingList[x][1])) 

    print (("Item Quantity:") , (ShoppingList[x][2])) 

    print (("ItemTotal:") , (ShoppingList[x][3])) 

    print ("") 

#Printing shopping list to user ^^^ 

     

         

  

for x in range (0 , len(ShoppingList)): 

    TotalCost = TotalCost + (ShoppingList[x][3]) 

#Calculationg total cost of the list ^^^ 

  

  

print ("Total shopping list cost:" , TotalCost) 

#Printing total cost of the list ^^^ 

  

  

  

SearchItem = str(input("Search an item:")) 

#Asking user for search ^^^ 

for x in range (0 , len(ShoppingList)): 

    if (ShoppingList[x][0] == SearchItem): 

        print (("Item Name:") , (ShoppingList[x][0])) 

        print (("Item Price:") , (ShoppingList[x][1])) 

        print (("Item Quantity:") , (ShoppingList[x][2])) 

        print (("ItemTotal:") , (ShoppingList[x][3])) 

#Searching array for user's request ^^^         

  

  

  

  

  

  

with open ("ShoppingList.txt" , "w") as ShoppingListFile: 

    for line in ShoppingList: 

        ShoppingListFile.write(",".join(str(line))) 

  

print ("") 

print ("Saved to file") 

#Attempt at writing the array to a file ^^^ 

print ("") 

print ("Thank you for shopping with Tosco Extra") 

#Saying goodbye to the user ^^^ 