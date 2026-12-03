
def find_max_consecutive_ones(nums):
    maximum = 0
    current = 0

    for num in nums:
        if num == 1:
            current += 1
            maximum = max(maximum, current)
        else:
            current = 0

    return maximum


def find_numbers_with_even_digits(nums):
    count = 0

    for num in nums:
        if len(str(num)) % 2 == 0:
            count += 1

    return count


def sorted_squares(nums):
    result = [0] * len(nums)
    left = 0
    right = len(nums) - 1
    position = len(nums) - 1

    while left <= right:
        if abs(nums[left]) > abs(nums[right]):
            result[position] = nums[left] ** 2
            left += 1
        else:
            result[position] = nums[right] ** 2
            right -= 1

        position -= 1

    return result


def duplicate_zeros(arr):
    zeros = arr.count(0)
    read = len(arr) - 1
    write = len(arr) + zeros - 1

    while read >= 0:
        if write < len(arr):
            arr[write] = arr[read]

        if arr[read] == 0:
            write -= 1
            if write < len(arr):
                arr[write] = 0

        read -= 1
        write -= 1

    return arr


def merge_sorted_arrays(nums1, m, nums2, n):
    i = m - 1
    j = n - 1
    k = m + n - 1

    while j >= 0:
        if i >= 0 and nums1[i] > nums2[j]:
            nums1[k] = nums1[i]
            i -= 1
        else:
            nums1[k] = nums2[j]
            j -= 1

        k -= 1

    return nums1


def remove_duplicates(nums):
    if len(nums) == 0:
        return 0

    k = 1

    for i in range(1, len(nums)):
        if nums[i] != nums[k - 1]:
            nums[k] = nums[i]
            k += 1

    return k


def check_if_double_exists(arr):
    seen = set()

    for num in arr:
        if 2 * num in seen or (num % 2 == 0 and num // 2 in seen):
            return True

        seen.add(num)

    return False


def valid_mountain_array(arr):
    if len(arr) < 3:
        return False

    i = 0

    while i + 1 < len(arr) and arr[i] < arr[i + 1]:
        i += 1

    if i == 0 or i == len(arr) - 1:
        return False

    while i + 1 < len(arr) and arr[i] > arr[i + 1]:
        i += 1

    return i == len(arr) - 1


def replace_elements(arr):
    maximum = -1

    for i in range(len(arr) - 1, -1, -1):
        current = arr[i]
        arr[i] = maximum
        maximum = max(maximum, current)

    return arr


def sort_array_by_parity(nums):
    left = 0
    right = len(nums) - 1

    while left < right:
        if nums[left] % 2 == 0:
            left += 1
        elif nums[right] % 2 != 0:
            right -= 1
        else:
            nums[left], nums[right] = nums[right], nums[left]
            left += 1
            right -= 1

    return nums


def main():
    print("ЛАБОРАТОРНА РОБОТА: МАСИВИ")
    print()

    print("1. Максимальна кількість одиниць:")
    print(find_max_consecutive_ones([1, 1, 0, 1, 1, 1]))

    print("\n2. Числа з парною кількістю цифр:")
    print(find_numbers_with_even_digits([12, 345, 2, 6, 7896]))

    print("\n3. Квадрати відсортованого масиву:")
    print(sorted_squares([-4, -1, 0, 3, 10]))

    print("\n4. Подвійні нулі:")
    print(duplicate_zeros([1, 0, 2, 3, 0, 4, 5, 0]))

    print("\n5. Об'єднання відсортованих масивів:")
    nums1 = [1, 2, 3, 0, 0, 0]
    nums2 = [2, 5, 6]
    print(merge_sorted_arrays(nums1, 3, nums2, 3))

    print("\n6. Видалення дублікатів:")
    nums = [0, 0, 1, 1, 1, 2, 2, 3, 3, 4]
    k = remove_duplicates(nums)
    print("Кількість унікальних елементів:", k)
    print("Масив:", nums[:k])

    print("\n7. Перевірка наявності числа та його подвійника:")
    print(check_if_double_exists([10, 2, 5, 3]))

    print("\n8. Перевірка гірського масиву:")
    print(valid_mountain_array([0, 3, 2, 1]))

    print("\n9. Заміна елементів найбільшими справа:")
    print(replace_elements([17, 18, 5, 4, 6, 1]))

    print("\n10. Сортування масиву за парністю:")
    print(sort_array_by_parity([3, 1, 2, 4]))


if __name__ == "__main__":
    main()
