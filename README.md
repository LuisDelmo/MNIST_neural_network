# MNIST Neural Network

A simple handwritten-digit recognition project built with TensorFlow/Keras and Pygame. The neural network is trained on the MNIST dataset and can classify digits drawn on a 28 × 28 canvas in a desktop window.

## Features

- Loads the MNIST dataset directly from IDX binary files.
- Normalizes image pixels to values between 0 and 1.
- Trains a fully connected neural network with three hidden layers.
- Saves the trained model as a Keras `.keras` file.
- Provides a Pygame interface for drawing and recognizing digits.

## Model architecture

The model receives a flattened 28 × 28 image containing 784 input values and uses the following layers:

```text
784 inputs → Dense(128, ReLU) → Dense(64, ReLU) → Dense(32, ReLU) → Dense(10, linear)
```

The output is interpreted with a softmax function, and the class with the highest probability is returned as the predicted digit.

## Requirements

- Python 3.10 or newer
- TensorFlow
- NumPy
- Pygame

The complete environment used for this project is listed in [`requiriments.txt`](requiriments.txt). The filename is intentionally kept as it is in the project; it can be renamed to `requirements.txt` if desired.

## Installation

1. Clone or download this repository and open a terminal in its root directory.

2. Create and activate a virtual environment:

   ```bash
   python -m venv .venv
   ```

   On Windows PowerShell:

   ```powershell
   .\.venv\Scripts\Activate.ps1
   ```

3. Install the dependencies:

   ```bash
   python -m pip install -r requiriments.txt
   ```

## Dataset setup

Download the original MNIST IDX files and place them in the following structure:

```text
data/
├── train-images-idx3-ubyte/
│   └── train-images-idx3-ubyte
└── train-labels-idx1-ubyte/
    └── train-labels-idx1-ubyte
```

The `data/` directory is ignored by Git, so the dataset must be downloaded separately.

Before training on a different computer, update the values of `train_images_path` and `label_path` in [`model.py`](model.py) to point to the local dataset files. The current paths are absolute Windows paths from the original development environment.

## Training the model

After setting up the dataset and paths, run:

```bash
python model.py
```

The script trains the network for 40 epochs and saves the resulting model to:

```text
saved_models/delmond_model.keras
```

## Using the drawing application

Once a trained model exists, start the Pygame application:

```bash
python game.py
```

Draw a digit on the canvas with the mouse and click **Guess number**. The predicted digit will appear below the button. Close the window to exit.

## Project structure

```text
.
├── data/                  # Local MNIST IDX files; not tracked by Git
├── saved_models/          # Saved Keras models
├── game.py                # Pygame drawing and prediction interface
├── load_images.py         # MNIST IDX file reader and normalization
├── model.py               # Model definition, training, and prediction helpers
├── read_images.ipynb      # Notebook for exploring or reading the images
└── requiriments.txt       # Python dependency list
```

## Notes

- The current training script uses only the MNIST training set and does not run an evaluation on the test set.
- The Pygame canvas uses binary black-and-white pixels, while the model was trained on grayscale MNIST images. This is sufficient for experimentation but may affect predictions for some drawing styles.
- The saved model must be present in `saved_models/` before running `game.py`.

## License

No license has been specified for this project yet.
