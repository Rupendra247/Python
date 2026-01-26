def get_data():
    h0 = int(input("Provide the number of houses with 0 occupancy: "))
    h1 = int(input("Provide the number of houses with 1 occupancy: "))
    h2 = int(input("Provide the number of houses with 2 occupancy: "))
    h3 = int(input("Provide the number of houses with 3 occupancy: "))
    h4 = int(input("Provide the number of houses with 4 occupancy: "))
    h5 = int(input("Provide the number of houses with 5 occupancy: "))
    hg6 = int(input("Provide the number of houses with more than 6 occupancy: "))

    return h0, h1, h2, h3, h4, h5, hg6

def cal_percentage(h0, h1, h2, h3, h4, h5, hg6):
    total = h0 + h1 + h2 + h3 + h4 + h5 + hg6
    return(
        h0 / total * 100,
        h1 / total * 100,
        h2 / total * 100,
        h3 / total * 100,
        h4 / total * 100,
        h5 / total * 100,
        hg6 / total * 100,
    )

def display_result(h0, h1, h2, h3, h4, h5, hg6, p0, p1, p2, p3, p4, p5, p6, pg6):
    occupants = ['0', '1', '2', '3', '4', '5', '6', '>6']
    houses = [h0, h1, h2, h3, h4, h5, hg6]
    percentage = [p0, p1, p2, p3, p4, p5, p6, pg6]
    print()

    print(f'{'occupants:':<12}',end="")  #occupants rows
    for o in occupants:
        print(f'{o:>7}',end="")
    print()

    print(f'{'No. houses:':<12}',end="")  #houses rows
    for h in houses:
        print(f'{h:>7}',end="")
    print()

    print(f'{'percentage:':<12}',end="")  #percentage rows
    for p in percentage:
        print(f'{p:>6.1f}%',end="")
    print()
houses = get_data()
percentage  = cal_percentage(*houses)
display_result(*houses, *percentage)
 
