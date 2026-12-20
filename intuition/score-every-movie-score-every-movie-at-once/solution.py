def scores(movies, taste):
    # movies: the catalogue (a numpy array), one row per movie: how much of each genre it has
    # taste: how much you like each genre (a numpy array), the same genres in the same order
    # return how much you'll enjoy each movie: one score per movie
    ans = []
    for movie in movies:
        p = 0
        for i in range(len(taste)):
            p+=movie[i]*taste[i]
        ans.append(p)
    return ans
