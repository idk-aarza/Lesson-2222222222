#Progress to find HCF/GCD

#Enter two numbers
numberLargest= int(input("Enter largest no:"))
numberSmallest= int(input("Enter smallest no"))

#Using eucliden algorithms
while(numberSmallest):
    numberStore= numberSmallest
    numberSmallest= numberLargest % numberSmallest
    numberLargest= numberStore
    
print("HCF is:", numberLargest)