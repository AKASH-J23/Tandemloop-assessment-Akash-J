from typing import List

def main(num: int) -> List[int]:
    ans: List[int] = []
    count: int = 1

    for i in range(1, num+1):
        if (i == 1):
            ans.append(i)
        elif (i % 2 == 0):
            continue
        else:
            count += 2
            ans.append(count)
            count += 2
            ans.append(count)
        
    return ans

ans: List[int] = main(8)
print(f"Final Answer: {ans}")