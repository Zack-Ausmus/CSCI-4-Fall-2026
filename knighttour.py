#tour de la mrknight

chessboard = [[0, 0, 0, 0, 0, 0, 0, 0],
              [0, 0, 0, 0, 0, 0, 0, 0],
              [0, 0, 0, 0, 0, 0, 0, 0],
              [0, 0, 0, 0, 0, 0, 0, 0],
              [0, 0, 0, 0, 0, 0, 0, 0],
              [0, 0, 0, 0, 0, 0, 0, 0],
              [0, 0, 0, 0, 0, 0, 0, 0],
              [0, 0, 0, 0, 0, 0, 0, 0],
             ] 

i = 7
j = 1
chessboard[i][j] = 1

#moves for knight once at c3 are (i = +/- 2, j = +/- 1 or i = +/- 1, j = +/- 2)
#represent all possible moves in a list
mrknightmoves = [(-2, -1),
                 (-2, 1) ,
                 (-1, -2),
                 (1, -2) ,
                 (2, -1) ,
                 (2, 1)  ,
                 (1, 2)  ,
                 (-1, 2) ,
                ]

for a, b in mrknightmoves:
    inew = i + a
    jnew = j + b

#a and b are our change in i and change in j repsectively 
#problemo = some moves put us out of the board ((6,-1), (8,-1), (9,0), (9,2), (8,3)) - lets create domain restriction
# we also need to restrict mrknight from revisting a square. unvisited squares are represented with 0, visited squares are not 0 

    if (inew > 7 or inew < 0) or (jnew > 7 or jnew < 0):
        continue

    if chessboard[inew][jnew] != 0:
        continue

    chessboard[inew][jnew] = 2

for row in chessboard:
    print(row)
#continue skips whatever indicie would place our mrknight off the board, as well as if our placeholder value is not 0, then we already visited that square so we skip
#now mrknight has moved to all valid locations from starting point. how to continue moving? 