import random, csv
NAMES=["Sand","Loamy sand","Sandy loam","Loam","Silt loam","Silt","Sandy clay loam","Clay loam","Silty clay loam","Sandy clay","Silty clay","Clay"]
def rule(s,z,c):
    if z+1.5*c<15: return 0
    if z+2*c<30: return 1
    if (7<=c<20 and s>52 and z+2*c>=30) or (c<7 and z<50 and z+2*c>=30): return 2
    if 7<=c<27 and 28<=z<50 and s<=52: return 3
    if (z>=50 and 12<=c<27) or (50<=z<80 and c<12): return 4
    if z>=80 and c<12: return 5
    if 20<=c<35 and z<28 and s>45: return 6
    if 27<=c<40 and 20<s<=45: return 7
    if 27<=c<40 and s<=20: return 8
    if c>=35 and s>45: return 9
    if c>=40 and z>=40: return 10
    if c>=40 and s<=45 and z<40: return 11
    return 3
random.seed(42)
with open("soil_dataset.csv","w",newline="") as f:
    w=csv.writer(f); w.writerow(["sand_pct","silt_pct","clay_pct","soil_type"])
    for _ in range(6500):
        a,b,d=[random.expovariate(1) for _ in range(3)]; t=a+b+d
        s,z,c=[round(v/t*100,1) for v in (a,b,d)]
        z=round(100-s-c,1)
        w.writerow([s,z,c,NAMES[rule(s,z,c)]])
