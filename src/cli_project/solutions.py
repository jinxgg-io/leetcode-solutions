from typing import List, Optional
from collections import deque, Counter
from itertools import permutations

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
    def length_of_longest_substring_set(s: str)-> int:
        symbols = set(s)
        len_s = len(s)
        sz = len(symbols)

        found_sz = 0
        found = ""

        print(f"s = {s}")
        print(f"{symbols}")

        if sz == len_s:
            return len_s

        for i in range(0, len_s):
            l = sz
            while l > found_sz:
                needle = s[i:i+l]
                if len(set(needle)) == len(needle) and len(found) < len(needle):
                    found = needle
                    found_sz = len(found)
                l -= 1
            if found_sz == sz:  # max len substring found we are done
                print(f"max substring found {found}")
                return found_sz
            if len(s[i:]) < found_sz:  # remainders are shorter than what we already found
                print(f"remainders are shorter than found {found}")
                return found_sz
            i += 1

        print(f"Found = {found}")
        return found_sz


if __name__ == "__main__":
    Solution.length_of_longest_substring_naive("aab")