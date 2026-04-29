# insertion sort function
def insertionSort(items):

    # outer loop that moves through every item in the list
    # starting at index 1
    for index in range(1, len(items)):

        # this is the value that needs to be sorted and inserted
        # in it's rightful place
        current = items[index]
        index2 = index
        # the inner loopchecks to see if the previous data item
        # is greater than the current item
        while (index2 > 0) and (items[index2-1] > current):
            # this line shuffles the data items along by one place
            items[index2] = items[index2-1]
            # this allows another data item to the left to be compared
            # to current
            index2 = index2 - 1
        # eventually current is inserted into it's ordered position
        items[index2] = current
    return items

items = [59, 63, 33, 10, 40]
print(insertionSort(items))
        
