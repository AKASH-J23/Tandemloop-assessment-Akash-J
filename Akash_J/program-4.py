from typing import List, Dict

def main(arr: List[int]) -> Dict[int, int]:
    ans: Dict[int, int] = {}

    for num in range(1, 10):
        count: int = 0
        for i in arr:
            if i % num == 0:
                count += 1
        ans[num] = count

    return ans

final_ans : Dict[int, int] = main([1,2,8,9,12,46,76,82,15,20,30])
print(f"FAnswer is {final_ans}")    