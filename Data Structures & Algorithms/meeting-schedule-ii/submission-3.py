"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

import heapq

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        '''
        list: [(times), (times)] : times = (start, end)

        minimum amount of rooms for no overlap

        iterate over each time:
        can it go in any current room? 
        yes -> put in that room
        no -> create new room, put in there 

        return amount of rooms


        current_end < room end?
        '''

        if not intervals:
            return 0

        intervals.sort(key=lambda x: (x.start, x.end))
        heap = [intervals[0].end]

        for x in intervals[1:]:
            start = x.start
            end = x.end

            if start >= heap[0]:
                heapq.heapreplace(heap, x.end)
            else:
                heapq.heappush(heap, x.end)

        return len(heap)


        


        '''
            if not intervals:
            return 0

        intervals.sort(key=lambda x: (x.start, x.end))
        rooms = [(intervals[0].start, intervals[0].end)]

        #print(rooms)
        for x in intervals[1:]:
            start = x.start
            end = x.end

            inserted = False
            r = 0
            while not inserted:
                if start < rooms[r][1]:
                    r += 1
                    if r == len(rooms):
                        #print("1")
                        rooms.append((start, end))
                        inserted = True
                else:
                    #print("2")
                    rooms[r] = (rooms[r][0], max(end, rooms[r][1]))
                    inserted = True

        #print(rooms)
        return len(rooms)
        '''








            
        