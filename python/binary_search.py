
def binary_search(nums, target):
    left_index = 0
    right_index = len(nums)
    nums.sort()
    print("sorted_num", nums)
    while (left_index < right_index):
        mid_index = (right_index + left_index) // 2
        if (target < nums[mid_index]):
            right_index = mid_index
        else:
            left_index = mid_index + 1

        if target == nums[mid_index]:
            return True          
    return False


if __name__ == "__main__":
    test_case_1 = ([1, 23, 3, 5, 64, 6, 9], 6, True)
    test_case_2 = ([5, 3, 9, 1, 3], 6, False) #1 3 3 5 9
    test_case_3 = ([], 6, False)
    test_case_4 = ([1,2,3,4,5,6,7,8], 8, True)
    test_case_5 = ([1,2,3,4,5,6,7,8], 1, True)
    print("test")
    print(binary_search(test_case_1[0], test_case_1[1]))
    print(binary_search(test_case_2[0], test_case_2[1]))
    print(binary_search(test_case_3[0], test_case_3[1]))
    print(binary_search(test_case_4[0], test_case_4[1]))
    print(binary_search(test_case_5[0], test_case_5[1]))