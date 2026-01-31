import math
def get_next_point(step):
    x = int(input('Input x{step} coordinates: '))
    y = int(input('Input y{step} coordinates: '))
    return(x ,y)
def cal_distance(p1,p2):
    x1,y1 = p1  # this is like p1 = x1 and p1 = x2
    x2,y2 = p2 
    distance = math.sqrt(( x2 - x1)** 2 + ( y2 - y1)** 2 )
    return distance
def main():
    print("----- Robot Program -----")
    current_point = (0, 0)
    total_distance = 0.0
    step = 1 
    while True:
        next_point = get_next_point(step)
        if next_point == (999, 999):
            break
        distance = cal_distance(current_point,next_point)
        total_distance += distance
        print(f"Step {step}: {distance:.2f} units")

        current_point = next_point
        step += 1
        print(f"\n Total distance is {total_distance:.2f} units")

if __name__ == "__main__":
    main()


    

     


