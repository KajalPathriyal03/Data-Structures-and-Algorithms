class Solution:
    def brokenCalc(self, st: int, ta: int) -> int:
        # trying to reach in reverse target --> start

        startValue=st
        target=ta

        if st==ta:
            return 0

        if startValue>target:
            return startValue-target
        
        ops=0
        while target!=startValue:
            if not target & 1:
                if target<startValue:
                    target+=1
                    
                else:
                    target//=2

            else:
                target+=1
            ops+=1

        return ops


            
        