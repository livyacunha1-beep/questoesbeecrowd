N = int(input())

in_interval = 0 
out_interval = 0

for _ in range(N):
    X = int(input())
    if 10 <= X <= 20:
        in_interval += 1
    else:
        out_interval += 1
        
    print(f'{in_interval} in')
    print(f'{out_interval} out')
    