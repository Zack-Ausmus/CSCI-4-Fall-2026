Pa1==100-(x+y)
Pa2==x
Pa3==y

#problemo is i do not explain A1, A2, or A3 solo, so if i get a generalized chain, this would not work
A1=[[A2,x],
    [A3,y]
    ]
A2=[A1,x]
A3=[A1,y]

#attempt 2
vertex1 = [A[0], Pa1]
vertex2 = [A[1], Pa2]
vertex3 = [A[2], Pa3]

A1 = vertex1



#fxn for any markov chain extra credit 
def f(A1):
