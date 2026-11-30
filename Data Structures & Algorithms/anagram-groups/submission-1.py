class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        item_box = {}
        for item in strs:
            key = "".join(sorted(item))
            if key not in item_box:
                item_box[key] = []
            item_box[key].append(item)

        return list(item_box.values())
