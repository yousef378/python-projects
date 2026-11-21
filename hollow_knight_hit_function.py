hp_1=int(input("type hp:"))
hit_1=int(input("type hit:"))
def hit_calc(hp, hit):
    if hp >5:
        return("plese enter 5 or less")
    else:
        hp=hp-hit
        if hp <0 or hp==0:
            return"deid"
        else:
            return hp

print(hit_calc(hp_1,hit_1))