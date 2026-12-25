n1[1:] = []
n2[3:5] = []
n3.clear()

k = n1 * 2
k = k + n2
n1 += n2

if k in pf:
    print(f"当前库存有 {k}")
else:
    print(f"当前库存没有 {k}")
    
n = len(scores)
s = sum(scores)
max = max(scores)
min = min(scores)
avg = s / n