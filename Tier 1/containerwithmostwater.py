class ContainerWithMostWater:
    def __init__(self, height):
        self.height = height
    
    def twoPointers(self):
        i = 0
        j = len(self.height) - 1
        max_area = 0

        while i < j:
            width = j - i
            shorter_wall = min(self.height[i], self.height[j])
            calc = width * shorter_wall
            if calc > max_area:
                max_area = calc
            
            if self.height[i] < self.height[j]:
                i += 1
            
            else:
                j -= 1

        
        print(max_area)
        return

height = [1, 8, 6, 2, 5, 4, 8, 3, 7]

cwmw = ContainerWithMostWater(height)
cwmw.twoPointers()