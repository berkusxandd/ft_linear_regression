import pandas as pd
import numpy as np
import matplotlib.pyplot as plt


def plot(arr):
    X = arr[:,0]
    Y = arr[:,1]
    plt.scatter(X, Y)
    plt.xlabel("price (normalized)")
    plt.ylabel("milage  (normalized)")
    plt.title("Scatter plot of normalized features")
    plt.grid(True)
    plt.show()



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
    df = df[["price","km"]]
    arr = df.to_numpy()
    return arr

def main():
    try:
        arr = get_set()
    except Exception as e:
        print(e)
        return
    
    arr_n = normalize_set(arr)
    plot(arr_n)
    print(arr_n)

if __name__ == '__main__':
    main()
