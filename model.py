import numpy as np
import tensorflow as tf
from keras.activations import linear,relu
from keras.layers import Dense
from load_images import Read_images

train_images_path = '/workspaces/MNIST_neural_network/data/train-images-idx3-ubyte/train-images-idx3-ubyte'
label_path = '/workspaces/MNIST_neural_network/data/train-labels-idx1-ubyte/train-labels-idx1-ubyte'

read_mnist = Read_images(train_images_path,label_path)
read_mnist.load_it()

X_train,y_train = read_mnist.get_train_data()

model = tf.keras.Sequential([
    tf.keras.Input(shape=(784,)),
    Dense(units=40,activation='relu'),
    Dense(units=15,activation='relu'),
    Dense(units=10,activation='linear')
], name = 'delmo_model'
)

model.compile(loss=tf.keras.losses.SparseCategoricalCrossentropy(from_logits=True),
              optimizer=tf.keras.optimizers.Adam(learning_rate=0.0001))

history = model.fit(X_train,y_train,epochs=40)