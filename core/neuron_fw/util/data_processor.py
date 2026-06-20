# goal: Building a neuron that should give answer to new input based on learned weights

# define static variable
MAX_ITER = 50

class Neuron:
    def __init__(self):
        self.w = 1
        self.b = 1
        self.l = 0.001

    def train(self,x_train, y_train):
        epoch = 1
        for x,y in zip(x_train,y_train):
            iter = 1
            predicted = x * self.w + self.b
            error = y - predicted
            while(abs(error) > 0.01 and iter < MAX_ITER):
                predicted = x * self.w + self.b
                error = y - predicted
                self.w += error * self.l * x
                iter += 1

            error_percentage = abs(((y - predicted)/y) * 100)
            accuracy = 100 - error_percentage
            print("Epoch:",epoch," | accuracy: ",accuracy, " | error: ",error_percentage)


    def test(self, x_test, y_test):
        accuracy = 0
        for x,y in zip(x_test, y_test):
            predicted = x * self.w + self.b
            error_percentage = abs(((y-predicted)/y)*100)
            accuracy = (accuracy+(100-error_percentage))/2
            print("predicted: ",predicted, " | actual: ",y)
        
        print("Accuracy: ",accuracy)
        print("Error % : ",error_percentage)

if __name__ == "__main__":
    x_train = [10,20,30,40]
    y_train = [20,40,60,80]
    x_test = [50,60,70]
    y_test = [100,120,140]
    neuron = Neuron()
    neuron.train(x_train, y_train)
    neuron.test(x_test, y_test)

"""
Result:
Epoch: 1  | accuracy:  99.7136791551489  | error:  0.28632084485110454
Epoch: 1  | accuracy:  99.98332531060625  | error:  0.01667468939375638
Epoch: 1  | accuracy:  99.9915666185303  | error:  0.008433381469702775
Epoch: 1  | accuracy:  99.98831239192926  | error:  0.011687608070740652
predicted:  99.74298743515754  | actual:  100
predicted:  119.49158492218906  | actual:  120
predicted:  139.24018240922058  | actual:  140
Accuracy:  87.09059019623905
Error % :  0.5427268505567285
"""