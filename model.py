import numpy as np
import tensorflow as tf
from keras.activations import linear,relu,softmax
from keras.layers import Dense
from load_images import Read_images

train_images_path = 'C:/Users/13234/Documents/MNIST_neural_network/MNIST_neural_network/data/train-images-idx3-ubyte/train-images-idx3-ubyte'
label_path = 'C:/Users/13234/Documents/MNIST_neural_network/MNIST_neural_network/data/train-labels-idx1-ubyte/train-labels-idx1-ubyte'

read_mnist = Read_images(train_images_path,label_path)
read_mnist.load_it()

X_train,y_train = read_mnist.get_train_data()

del_model = tf.keras.Sequential([
    tf.keras.Input(shape=(784,)),
    Dense(units=40,activation='relu'),
    Dense(units=15,activation='relu'),
    Dense(units=10,activation='linear')
], name = 'delmo_model'
)

del_model.compile(loss=tf.keras.losses.SparseCategoricalCrossentropy(from_logits=True),
              optimizer=tf.keras.optimizers.Adam(learning_rate=0.0001))

history = del_model.fit(X_train,y_train,epochs=40)

def interpret(tensor):
    tensor = softmax(tensor)
    values, indices = tf.math.top_k(tensor, k=1)

    return int(indices[0,0])
    # return values,guess
