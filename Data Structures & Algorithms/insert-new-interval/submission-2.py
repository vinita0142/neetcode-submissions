class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        intervals.sort(key=lambda x:x[0])


        result=[]

        for i in range(len(intervals)):

            #case1 existing comes before new 


            if intervals[i][1]<newInterval[0]:
                result.append(intervals[i])
            

            #case 2 exiting intervals comes after new

            elif intervals[i][0]>newInterval[1]:
                result.append(newInterval)
                return result + intervals[i::]
            
            else:
                newInterval[0]=min(newInterval[0],intervals[i][0])
                newInterval[1]=max(newInterval[1],intervals[i][1])
        result.append(newInterval)
        return result

        
