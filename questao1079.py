N = int(input())

for _ in range(N):
    valores = input().split()
    
    v1, v2, v3 = map(float, valores)
    
    media = (v1*2 + v2*3 + v3*5) / 10
   
    print(f"{media:.1f}")