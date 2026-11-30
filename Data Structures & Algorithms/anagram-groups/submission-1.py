class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # item_box = {}
        # for item in strs:
        #     item_box["".join(sorted(item))]=[]
        # for st in strs :
        #     item_box["".join(sorted(st))].append(st)

        # result = list(item_box.values())
        # return result
        item_box = {}
        for item in strs:
            key = "".join(sorted(item))
            if key not in item_box:
                item_box[key] = []
            item_box[key].append(item)

        return list(item_box.values())