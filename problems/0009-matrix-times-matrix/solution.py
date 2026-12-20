def matrixmul(a:list[list[int|float]],
              b:list[list[int|float]])-> list[list[int|float]]:
    n,m = len(a),len(a[0])
    x,y = len(b),len(b[0])
    if m !=x:
        return -1
    ans = [[0 for _ in range(y)] for _ in range(n)]
    for i in range(n):
        for j in range(y):
            for k in range(m):
                ans[i][j]+=a[i][k]*b[k][j]

    return ans