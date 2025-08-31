def merge_sort(list):
    if len(list) > 1:
        media = len(list) // 2
        left = list[:media]
        right = list[media:] 

        merge_sort(left)
        merge_sort(right)
        
        i = 0
        j = 0 
        k = 0

        while i < len(left) and j < len(right):
            if left[i] < right[j]:
                list[k] = left[i]
                i += 1
            else:
                list[k] = right[j]
                j += 1
            k += 1
            
        # Copy any remaining elements from either half
        while i < len(left):
            list[k] = left[i]
            i += 1
            k += 1

        while j < len(right):
            list[k] = right[j]
            j += 1
            k += 1


if __name__ == "__main__":
    my_list = [111,23,45,514,632,78,47,532,45,352,4543,51344,52133,21,425,454,62168,6504,-6135,6895134,54,35,1675,133]
    print("Original list:", my_list)
    merge_sort(my_list)
    print("Sorted list:", my_list)