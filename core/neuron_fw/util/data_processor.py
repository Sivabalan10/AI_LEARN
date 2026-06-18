
# define static variable
MAX_ITER = 50

def neuron(x1, x2, expected):
    w1 = 1 # static weight
    w2 = 1 # static weight
    b = 1
    iter = 1
    l = 0.001
    actual = x1*w1 + x2*w2 + b
    error = expected - actual

    while(abs(error) > 0.01 and iter < MAX_ITER):
        actual = x1*w1 + x2*w2 + b
        error = expected - actual

        w1 += error * l * x1
        w2 += error * l * x2

        iter += 1

    error_percentage = abs(((expected - actual)/expected) * 100)
    accuracy = 100 - error_percentage

    print("iter:",iter)
    print("w1,w2 :",w1,",",w2)
    print("error: ",error)
    print("accuracy: ",accuracy)
    print("Error percentage %: ",error_percentage)
    print("output: ",actual)


def activation(neuron):
    if neuron > 2:
        return True
    return False

if __name__ == "__main__":
    x1 = 12
    x2 = 14
    expected = 100
    neuron(x1, x2, expected)

