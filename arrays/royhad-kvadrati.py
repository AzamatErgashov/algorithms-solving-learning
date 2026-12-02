def sortedSquares(nums: list) -> list:
    head_list , end_list = 0, len(nums) - 1
    result = []

    while head_list <= end_list:
        if abs(nums[head_list]) < abs(nums[end_list]):
            result.append(nums[end_list] ** 2)
            end_list -= 1
        else:
            result.append(nums[head_list ** 2])
            head_list += 1
    result.reverse()

    return result