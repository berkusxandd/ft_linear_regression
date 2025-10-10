import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import argparse
class LinearRegTrain:
    def __init__(self, arr):
        self.arr = arr
        self.t0 = 0
        self.t1 = 0
        self.alpha = 0.005

    def estimateY(self, i):
         return (self.t0 + self.t1 * self.arr[:,0][i])
         
    def learn(self):
        xs = self.arr[:, 0]
        ys = self.arr[:,1]
        t0_gr = 0
        t1_gr = 0
        m = len(self.arr[:,1])
        for i in range(0, m):
            t0_gr += self.estimateY(i) - ys[i] #estimatePrice - price 
            t1_gr += (self.estimateY(i) - ys[i]) * xs[i] #(estimatePrice(mileage[i]) − price[i]) ∗ mileage[i]
        
        new_t0 = self.t0 - self.alpha * (1/m) * t0_gr
        new_t1 = self.t1 - self.alpha * (1/m) * t1_gr

        return (new_t0,new_t1)
    
    def get_cost(self):
        m = len(self.arr[:,1])
        total = 0
        for i in range(0,m):
            total += (self.estimateY(i) - self.arr[:,1][i]) ** 2  #sq(estimate - real)

        return ((1/(2 * m)) * total)
    
    def iterate(self):
         iteration = 0
         while (iteration < 501):
            print("iteration: " + str(iteration))
            print("t0: " + str(self.t0))
            print("t1: " + str(self.t1))
            print("cost: " + str(self.get_cost()))
            new_t0,new_t1 = self.learn()
            self.t0 = new_t0
            self.t1 = new_t1
            iteration += 1

def get_std(v):
        mean = sum(v) / len(v)
        diff_sq = ((vi - mean) **2 for vi in v)
        var = sum(diff_sq) / len(v)
        return (var ** 0.5)

def normalize_set(arr):
        X = arr[:, 0]
        Y = arr[:,1]
        mean_x = sum(X) / len(X)
        mean_y = sum(Y) / len(Y)
        x_norm = (X - mean_x) / get_std(X)
        y_norm = (Y - mean_y) / get_std(Y)

        data_norm = np.column_stack((x_norm, y_norm))
        return data_norm


def get_set():
        try:
            df = pd.read_csv('data.csv')
        except Exception as e:
            raise e
        df.columns=["km","price"]
        arr = df.to_numpy()
        return arr

def get_unscaled_thetas(arr,t0,t1):
    X = arr[:, 0]
    Y = arr[:,1]
    mean_x = sum(X) / len(X)
    mean_y = sum(Y) / len(Y)
    std_x = get_std(X)
    std_y = get_std(Y)

    t1_unscaled = t1 * (std_y / std_x)
    t0_unscaled = mean_y + std_y * (t0 - t1 * mean_x / std_x)

    return (t0_unscaled, t1_unscaled)

def linear_fn(xv, t0, t1):
    return (t0 + t1 * xv)
    
def draw_graph(arr, t0, t1, regression=False):
    X = arr[:,0]
    Y = arr[:,1]
    plt.scatter(X, Y)
    plt.xlabel("milage")
    plt.ylabel("price")
    plt.title("milage and price")
    if regression:
        x_line = np.linspace(min(X), max(X), 100)
        y_line = linear_fn(x_line, t0, t1)
        plt.plot(x_line, y_line, color='red', label='Regression Line')
    plt.grid(True)
    plt.show()
         


def main():
    parser = argparse.ArgumentParser(description="Linear Regression with Gradient Descent")
    parser.add_argument("--showgraph", type=bool, default=False)
    parser.add_argument("--showregression", type=bool, default=False)
    args = parser.parse_args()
    try:
        arr = get_set()
        arr_n = normalize_set(arr)

    except Exception as e:
        print(e)
        return
    lr = LinearRegTrain(arr_n)
    lr.iterate()
    t0_unscaled, t1_unscaled = get_unscaled_thetas(arr, lr.t0,lr.t1)
    if args.showgraph:
        draw_graph(arr,t0_unscaled, t1_unscaled, args.showregression)
    with open("thetas", "w") as f:
         f.write(str(t0_unscaled) + "\n")
         f.write(str(t1_unscaled))

if __name__ == '__main__':
    main()
