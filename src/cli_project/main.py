#!/usr/bin/env python3
"""
Main entry point for the CLI application.
"""

import argparse
import sys
from typing import List, Optional

from . import __version__
from .core import CLIApp
from .solutions import Solution, ListNode


def create_parser() -> argparse.ArgumentParser:
    """Create and configure the argument parser."""
    parser = argparse.ArgumentParser(
        description="A sample command line application",
        prog="cli-project"
    )

    parser.add_argument(
        "--version",
        action="version",
        version=f"%(prog)s {__version__}"
    )

    parser.add_argument(
        "-v", "--verbose",
        action="store_true",
        help="Enable verbose output"
    )

    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    # Example subcommand
    hello_parser = subparsers.add_parser("hello", help="Say hello")
    hello_parser.add_argument(
        "name",
        nargs="?",
        default="World",
        help="Name to greet (default: World)"
    )

    return parser


def test_add_two_lists() -> Optional[ListNode]:
    ptr_l1 = l1 = ListNode()
    ptr_l1.val = 2

    ptr_l1.next = ListNode()
    ptr_l1 = ptr_l1.next
    ptr_l1.val = 4

    ptr_l1.next = ListNode()
    ptr_l1 = ptr_l1.next
    ptr_l1.val = 3

    ptr_l2 = l2 = ListNode()
    ptr_l2.val = 5

    ptr_l2.next = ListNode()
    ptr_l2 = ptr_l2.next
    ptr_l2.val = 6

    ptr_l2.next = ListNode()
    ptr_l2 = ptr_l2.next
    ptr_l2.val = 4

    l = Solution.add_two_numbers(l1, l2)
    print(f"list = {l}")
    ptr_l = l
    ll = list()
    while ptr_l:
        ll.append(ptr_l.val)
        ptr_l = ptr_l.next
    print(f"list = {ll}")


def test_two_sum() -> List[int]:
    nums = [2, 5, 5, 11]
    print(f"nums={nums}\n")
    s = Solution.two_sum(nums=[2, 5, 5, 11], target=10)
    print(f"Two sum result is: {s}")
    return s


def test_longest_substring():
    _ = Solution.length_of_longest_substring_naive("abcabcbb")
    _ = Solution.length_of_longest_substring_naive("bbbbb")
    _ = Solution.length_of_longest_substring_naive("pwwkew")
    _ = Solution.length_of_longest_substring_naive("")
    _ = Solution.length_of_longest_substring_naive(" ")
    _ = Solution.length_of_longest_substring_naive("aur")
    _ = Solution.length_of_longest_substring_naive("aab")


def main() -> int:
    """Main entry point."""
    parser = create_parser()
    args = parser.parse_args()

    if not args.command:
        parser.print_help()
        return 1

    app = CLIApp(verbose=args.verbose)

    #  TODO: Fix this to take command line parameters and launch tests based on them
    # test_add_two_lists()
    # test_two_sum()
    # test_longest_substring()
    #
    # print(f"len = {Solution.length_of_longest_substring_set("abcabcbb")}")
    # print(f"len = {Solution.length_of_longest_substring_set("yrumpkqjfdx")}")
    # print(f"len = {Solution.length_of_longest_substring_set("pwwkew")}")
    # print(f"len = {Solution.length_of_longest_substring_set("ciridmtxsgaryv")}")
    # print(f"len = {Solution.lengthOfLongestSubstringFast("bbbbbbbbbcbbabbbb")}")
    # print(f"len = {Solution.length_of_longest_substring_set("bbbbbbbbbbbbbbbbb")}")
    # Solution.binary_search(nums=[1, 3, 4, 7, 9, 11])
    print(f"median = {Solution.find_median_sorted_arrays(nums1=[100, 101, 102], nums2=[1, 2, 3, 4, 5, 6])}")
    print(f"median = {Solution.find_median_sorted_arrays(nums1=[1, 2, 3], nums2=[100, 101, 102, 103, 104, 105])}")
    print(f"median = {Solution.find_median_sorted_arrays(nums1=[1, 3, 8], nums2=[7, 9, 10, 11])}")
    print(f"median = {Solution.find_median_sorted_arrays(nums1=[], nums2=[10, 20, 30, 40, 50])}")
    print(f"median = {Solution.find_median_sorted_arrays(nums1=[], nums2=[10, 20, 30, 40])}")

    try:
        if args.command == "hello":
            app.hello(args.name)
        else:
            print(f"Unknown command: {args.command}", file=sys.stderr)
            return 1
    except KeyboardInterrupt:
        print("\nInterrupted by user", file=sys.stderr)
        return 130
    except Exception as e:
        if args.verbose:
            raise
        print(f"Error: {e}", file=sys.stderr)
        return 1

    return 0


if __name__ == "__main__":
    sys.exit(main())
