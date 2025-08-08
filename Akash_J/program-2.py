from typing import List

def main(num: int) -> List[int]:
    ans: List[int] = []
    count: int = 1

    for i in range(1, num+1):
        if (i == 1):
            ans.append(i)
        else:
            count += 2
            ans.append(count)

    return ans

def optimized_one(num: int) -> List[int]:
    return [ 1 + 2*i for i in range(num)]

normal: List[int] = main(6)
optimal: List[int] = optimized_one(8)
print(f"This is Normal -> {normal} \nThis is optimal -> {optimal}")
