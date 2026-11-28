import sys
def wages(day,daily,bonus=200):
    return day*daily+bonus
if __name__ == '__main__':
    
    day = int(sys.argv[1])
    daily = int(sys.argv[2])
    name = sys.argv[3]
    print("day: ",day)
    print("daily: ",daily)
    print("name: ",name)
    print("total wages: ",wages(day,daily,bonus=200))