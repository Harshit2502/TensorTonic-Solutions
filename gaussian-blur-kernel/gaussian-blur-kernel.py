import math

def gaussian_kernel(size: int, sigma: float) -> list:
    """
    Returns a square two-dimensional list.
    """
    # Write code here
    center = size//2
    kernel = []
    total=0.0
    for row in range(size):
        kernal_row=[]
        for column in range(size):
            x = column - center
            y = row - center
            weight = math.exp(-(x*x+y*y)/(2*sigma*sigma))
            kernal_row.append(weight)
            total+=weight
        kernel.append(kernal_row)
    return [[weight/total for weight in row]for row in kernel]
        
    