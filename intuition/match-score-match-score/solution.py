def match(taste, movie):
    how_much = 0 
    # taste: how much you like each genre [action, romance, horror, comedy]
    # movie: how much of each genre the movie has
    action1, romance1, horror1, comedy1 = taste
    action2, romance2, horror2, comedy2 = movie
    how_much = action1*action2 + romance1*romance2 + horror1*horror2 + comedy1*comedy2
    # return one number: how much you'll enjoy it
    return how_much