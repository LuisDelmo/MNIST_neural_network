import numpy as np
import tensorflow as tf
from keras.activations import linear,relu,softmax
from keras.layers import Dense
from load_images import Read_images






def train():

    del_model = tf.keras.Sequential([
        tf.keras.Input(shape=(784,)),
        Dense(units=128,activation='relu'),
        Dense(units=64,activation='relu'),
        Dense(units=32,activation='relu'),
        Dense(units=10,activation='linear')
    ], name = 'delmo_model'
    )

    del_model.compile(loss=tf.keras.losses.SparseCategoricalCrossentropy(from_logits=True),
            optimizer=tf.keras.optimizers.Adam(learning_rate=0.0001))

    
    train_images_path = 'C:/Users/13234/Documents/MNIST_neural_network/MNIST_neural_network/data/train-images-idx3-ubyte/train-images-idx3-ubyte'
    label_path = 'C:/Users/13234/Documents/MNIST_neural_network/MNIST_neural_network/data/train-labels-idx1-ubyte/train-labels-idx1-ubyte'

    read_mnist = Read_images(train_images_path,label_path)
    read_mnist.load_it()

    X_train,y_train = read_mnist.get_train_data()

    history = del_model.fit(X_train,y_train,epochs=40)
    del_model.save('C:\\Users\\13234\\Documents\\MNIST_neural_network\\MNIST_neural_network\\saved_models\\delmond_model.keras')

def interpret(tensor):
    tensor = softmax(tensor)
    values, indices = tf.math.top_k(tensor, k=1)

    return int(indices[0,0])
    # return values,guess


def load_model(model_name):

    this_model = tf.keras.models.load_model("saved_models\\delmond_model.keras")

    return this_model




def main():
    train()


if __name__ == '__main__':
    main()