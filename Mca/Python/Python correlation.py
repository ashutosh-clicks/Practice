#Correlation

import numpy as np
def correlation(X,Y):

    Xbar = np.mean(X)
    Ybar = np.mean(Y)
    x = X-Xbar
    y = Y-Ybar

    numerator = np.sum(x*y)
    denominator = np.sqrt((np.sum(x**2))*(np.sum(y**2)))
    cor = numerator/denominator
    return cor

a = np.array([[10,20,30,40,50]])
y = np.array([[12,25,28,45,48]])

print("The Cor(X,Y) is:", correlation(a,y))