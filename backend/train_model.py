import os
import json
import numpy as np
import tensorflow as tf
from pathlib import Path
from tensorflow.keras.applications import MobileNetV2
from tensorflow.keras.layers import Dense, GlobalAveragePooling2D, Dropout
from tensorflow.keras.models import Model
from tensorflow.keras.preprocessing.image import ImageDataGenerator
from tensorflow.keras.callbacks import ModelCheckpoint, EarlyStopping

# Use absolute paths to avoid Windows path separator issues
BASE_DIR = Path(__file__).resolve().parent
# Use short path to avoid Windows 260-char MAX_PATH limit
_short = Path('C:/pd/dataset/New Plant Diseases Dataset(Augmented)/New Plant Diseases Dataset(Augmented)')
_long = BASE_DIR / 'dataset' / 'New Plant Diseases Dataset(Augmented)' / 'New Plant Diseases Dataset(Augmented)'
DATASET_PATH = _short if _short.exists() else _long
TRAIN_PATH = str(DATASET_PATH / 'train')

# Find valid folder automatically
if (DATASET_PATH / 'valid').exists():
    VALID_PATH = str(DATASET_PATH / 'valid')
elif (DATASET_PATH / 'validation').exists():
    VALID_PATH = str(DATASET_PATH / 'validation')
else:
    VALID_PATH = TRAIN_PATH

MODEL_SAVE_PATH = str(BASE_DIR / 'app' / 'ml' / 'plant_disease_model.h5')
CLASS_INDICES_PATH = str(BASE_DIR / 'app' / 'ml' / 'class_indices.json')

def download_dataset():
    print("Downloading PlantVillage dataset from Kaggle...")
    os.system(f'kaggle datasets download -d vipoooool/new-plant-diseases-dataset --unzip -p "{BASE_DIR / "dataset"}"')
    print("Download complete!")

IMG_SIZE = (224, 224)
BATCH_SIZE = 32
EPOCHS = 10

def train():
    # Check if dataset exists
    if not os.path.exists(TRAIN_PATH):
        download_dataset()

    # Data generators
    train_gen = ImageDataGenerator(
        rescale=1./255,
        rotation_range=20,
        width_shift_range=0.2,
        height_shift_range=0.2,
        horizontal_flip=True
    )

    valid_gen = ImageDataGenerator(rescale=1./255)

    train_data = train_gen.flow_from_directory(
        TRAIN_PATH,
        target_size=IMG_SIZE,
        batch_size=BATCH_SIZE,
        class_mode='categorical'
    )

    valid_data = valid_gen.flow_from_directory(
        VALID_PATH,
        target_size=IMG_SIZE,
        batch_size=BATCH_SIZE,
        class_mode='categorical'
    )

    num_classes = len(train_data.class_indices)
    print(f"Number of classes found: {num_classes}")
    print(f"Class labels: {list(train_data.class_indices.keys())}")

    # Save class indices for prediction
    with open(CLASS_INDICES_PATH, 'w') as f:
        json.dump(train_data.class_indices, f)
    print("Class indices saved to app/ml/class_indices.json")

    # Build model
    base_model = MobileNetV2(
        input_shape=(224, 224, 3),
        include_top=False,
        weights='imagenet'
    )
    base_model.trainable = False

    x = base_model.output
    x = GlobalAveragePooling2D()(x)
    x = Dense(256, activation='relu')(x)
    x = Dropout(0.3)(x)
    outputs = Dense(num_classes, activation='softmax')(x)

    model = Model(inputs=base_model.input, outputs=outputs)

    model.compile(
        optimizer='adam',
        loss='categorical_crossentropy',
        metrics=['accuracy']
    )

    model.summary()

    # Callbacks
    callbacks = [
        ModelCheckpoint(MODEL_SAVE_PATH, save_best_only=True, monitor='val_accuracy', verbose=1),
        EarlyStopping(patience=3, restore_best_weights=True, verbose=1)
    ]

    # Train
    print("\nStarting training...")
    history = model.fit(
        train_data,
        validation_data=valid_data,
        epochs=EPOCHS,
        callbacks=callbacks
    )

    print(f"\nTraining complete!")
    print(f"Model saved to: {MODEL_SAVE_PATH}")
    print(f"Final validation accuracy: {max(history.history['val_accuracy'])*100:.2f}%")

if __name__ == '__main__':
    train()
