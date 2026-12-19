class Solution:
    def suggestedProducts(self, products: List[str], searchWord: str) -> List[List[str]]:
        products.sort()
        left, right = 0, len(products) - 1   
        res = []

        for i, ch in enumerate(searchWord):
            while left <= right and (i >= len(products[left]) or ch != products[left][i]):
                left += 1
            while left <= right >= 0 and (i >= len(products[right]) or ch != products[right][i]):
                right -= 1
            if left <= right and i < len(products[left]) and ch == products[left][i]:
                res.append(products[left:min(left + 3, right + 1)])
            else:
                res.append([])
        return res