import bisect
from collections import deque
from typing import List, Optional

from .perf import timer


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    @staticmethod
    @timer
    def two_sum(nums: List[int], target: int) -> List[int]:
        num_pos = dict()
        for i, val in enumerate(nums):
            try:
                num_pos[val].append(i)
            except KeyError:
                num_pos[val] = deque([])
                num_pos[val].append(i)

        for i, val in enumerate(nums):
            pos_val = num_pos[val].popleft()
            r = target - val
            try:
                if len(num_pos[r]) > 0:
                    return [pos_val, num_pos[r].popleft()]
                else:
                    continue
            except KeyError as e:
                continue
        return []

    @staticmethod
    @timer
    def add_two_numbers(l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        l = ListNode()
        carry = 0
        ptr_l1 = l1
        ptr_l2 = l2
        ptr_l = l
        while ptr_l1 or ptr_l2:
            val1 = ptr_l1.val if ptr_l1 else 0
            val2 = ptr_l2.val if ptr_l2 else 0
            new_val = carry + val1 + val2
            carry = new_val // 10
            ptr_l.val = new_val % 10
            if ptr_l1:
                ptr_l1 = ptr_l1.next
            if ptr_l2:
                ptr_l2 = ptr_l2.next
            if ptr_l2 or ptr_l1 or carry:
                next_node = ListNode()
                ptr_l.next = next_node
                ptr_l = ptr_l.next
            if carry and not (ptr_l2 and ptr_l1):
                ptr_l.val = carry

        return l

    @staticmethod
    @timer
    def length_of_longest_substring_naive(s: str) -> int:
        print(f"Entire string: \"{s}\"")
        sz = len(s)
        if sz == 0:
            return 0
        elif sz == 1:
            return 1

        substrs = dict()
        y = 0
        maxval = ""
        maxlen = 0
        while y < sz:
            n = s[y]
            substrsz = 1
            for x in range(y + 1, sz + 1):
                try:
                    if s[x] not in n:
                        n += s[x]
                        substrsz += 1
                    else:
                        if maxlen < substrsz:
                            maxlen = substrsz
                            maxval = n
                        try:
                            _ = substrs[n]
                        except KeyError:
                            substrs[n] = substrsz
                        break
                except IndexError:
                    if maxlen < substrsz:
                        maxlen = substrsz
                        maxval = n
                    try:
                        _ = substrs[n]
                    except KeyError:
                        substrs[n] = len(n)
                    break
            y += 1

        print(f"maxval = {maxval}, maxlen = {maxlen}")
        # if not bool(substrs):
        #     return len(s)
        print(f"Substrings = {substrs}")
        max_val = max(substrs, key=substrs.get)
        print(f"Longest substring = {max(substrs, key=substrs.get)}")
        return len(max_val)

    @staticmethod
    @timer
    def length_of_longest_substring_set(s: str) -> int:
        symbols = set(s)
        len_s = len(s)
        sz = len(symbols)

        found_sz = 0
        found = ""

        # print(f"s = {s}")
        # print(f"{symbols}")

        if sz == len_s:
            return len_s

        for i in range(len_s):
            l = sz
            while l > found_sz:
                needle = s[i:i + l]
                sz_needle = len(needle)
                if len(set(needle)) == sz_needle and len(found) < sz_needle:
                    found = needle
                    found_sz = len(found)
                l -= 1
            if found_sz == sz:  # max len substring found we are done
                # print(f"max substring found {found}")
                return found_sz
            if len(s[i:]) < found_sz:  # remainders are shorter than what we already found
                # print(f"remainders are shorter than found {found}")
                return found_sz
            i += 1

        # print(f"Found = {found}")
        return found_sz

    @staticmethod
    @timer
    def lengthOfLongestSubstringFast(s: str) -> int:
        # this is official solution runtime <= 2ms
        seen = set()
        left = 0
        max_len = 0
        for right in range(len(s)):
            # print(f"s[right] = {s[right]}, seen = {seen}")
            while s[right] in seen:
                # print(f"s[right] = {s[right]}, s[left] = {s[left]}, seen = {seen}")
                seen.remove(s[left])
                left += 1
            seen.add(s[right])
            # print(f"max_len = {max_len}, len(seen) = {len(seen)}")
            max_len = max(max_len, len(seen))
        return max_len

    @staticmethod
    @timer
    def find_median_sorted_arrays(nums1: List[int], nums2: List[int]) -> float:
        # Superfast / supercharged implementation O(Log(Min(N,M)))
        nums1_sz = len(nums1)
        nums2_sz = len(nums2)

        # binary search in the shorter list and adjust partitions in the longer list
        # a is an alias for the shorter list, b is the longer one
        if nums1_sz < nums2_sz:
            a = nums1
            b = nums2
        else:
            a = nums2
            b = nums1

        total: int = nums1_sz + nums2_sz
        half: int = total // 2

        # initial partition boundaries set to the size of the smaller list
        left: int = 0
        right: int = len(a)
        while left <= right:
            # pick index i in a and j in b such that, i is the middle of a
            # and j is adjusted in such a manner that b is complement to a
            i = (left + right) // 2
            j = half - i

            # initialize and adjust a and b partition boundaries
            neg_inf = float('-inf')
            pos_inf = float('inf')
            aleft = a[i - 1] if i > 0 else neg_inf
            aright = a[i] if i < len(a) else pos_inf
            bleft = b[j - 1] if j > 0 else neg_inf
            bright = b[j] if j < len(b) else pos_inf

            if aleft <= bright and bleft <= aright:
                if total % 2 == 0:
                    # max from left boundaries of both partitions and min of both right boundaries
                    # to ensure convergence to the middle
                    return (max(aleft, bleft) + min(aright, bright)) / 2
                else:
                    # min of right boundary to ensure convergence with middle
                    return min(aright, bright)
            elif aleft > bright:
                right = i - 1
            else:
                left = i + 1
        return 0

    @staticmethod
    @timer
    def binary_search(nums: List[int]):
        arr = [1, 3, 4, 7, 9, 11]

        # Find index to insert 5 while keeping arr sorted
        idx = bisect.bisect_left(arr, 5)  # → 2

        # Check if element exists
        if idx < len(arr) and arr[idx] == 5:
            print(f"Found at index: {idx}")
        else:
            print(f"Not found, bisect left idx: {idx}")


if __name__ == "__main__":
    Solution.lengthOfLongestSubstringFast("bbbbbbbbbcbbabbbb")
