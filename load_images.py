import numpy as np

class Read_images:
    def __init__(self,train_images_path,label_path):
        self.train_images_path = train_images_path
        self.label_path = label_path
        self.X_train = None
        self.y_train = None

    def load_it(self):
        with open(self.train_images_path,'rb') as file:
            magic = int.from_bytes(file.read(4),'big')
            recipe = []
            if magic == 2051:
                for i in range(3):
                    recipe.append(int.from_bytes(file.read(4),'big'))

                recipe = tuple(recipe)
                data = file.read()

                images = np.frombuffer(data,'uint8')
                images = images.reshape((recipe[0],recipe[1]*recipe[2]))
                self.X_train = images

        with open(self.label_path,'rb') as file:
            magic = int.from_bytes(file.read(4),'big')
            if magic == 2049:
                label_shape = int.from_bytes(file.read(4),'big')
                label_data = file.read()
                labels = np.frombuffer(label_data,'uint8')
                self.y_train = labels

    def get_train_data(self):

        normalizedX = self.X_train / 255



        return normalizedX,self.y_train


