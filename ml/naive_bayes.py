X = ['Low', 'Low', 'High', 'High', 'High', 'Low', 'High']
Y = ['Fail', 'Fail', 'Pass', 'Pass', 'Pass', 'Fail', 'Pass']

def prior(label):
    return Y.count(label) / len(Y)

def likelihood(x, label):
    c = 0
    t = 0
    for i in range(len(X)):
        if Y[i] == label:
            t += 1
            if X[i] == x:
                c += 1
    return c / t

def predict(x):
    p_pass = likelihood(x, 'Pass') * prior('Pass')
    p_fail = likelihood(x, 'Fail') * prior('Fail')
    if p_pass > p_fail:
        return "Pass"
    else:
        return "Fail"

print(predict("Low"))
print(predict("High"))