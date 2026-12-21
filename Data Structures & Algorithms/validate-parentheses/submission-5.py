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
                # it is closed bracket, pop and check with brack_maps
                if len(stack) == 0 :
                    return False

                popped_brack = stack.pop()
                if not popped_brack == brack_maps[brack]:
                    return False
            else:
                stack.append(brack)
        if len(stack) != 0: 
            return False
        return True