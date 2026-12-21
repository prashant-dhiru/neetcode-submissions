class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        brack_maps = {
            "}":"{",
            "]":"[",
            ")":"("
        }

        for brack in s:
            if (brack in brack_maps) :
                if len(stack) == 0 :
                    return False

                if stack.pop() != brack_maps[brack]:
                    return False
            else:
                stack.append(brack)
        if len(stack) != 0: 
            return False
        return True