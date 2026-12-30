import numpy as np
from PIL import Image
import os
import json

model = None
class_indices = None

def get_class_labels():
    global class_indices
    if class_indices is None:
        indices_path = os.path.join(os.path.dirname(__file__), 'class_indices.json')
        if os.path.exists(indices_path):
            with open(indices_path, 'r') as f:
                raw = json.load(f)
            # Reverse: index -> label
            class_indices = {v: k for k, v in raw.items()}
        else:
            # Default fallback labels
            class_indices = {
                0: 'Apple___Apple_scab', 1: 'Apple___Black_rot',
                2: 'Apple___Cedar_apple_rust', 3: 'Apple___healthy',
                4: 'Blueberry___healthy', 5: 'Cherry___Powdery_mildew',
                6: 'Cherry___healthy', 7: 'Corn___Cercospora_leaf_spot',
                8: 'Corn___Common_rust', 9: 'Corn___Northern_Leaf_Blight',
                10: 'Corn___healthy', 11: 'Grape___Black_rot',
                12: 'Grape___Esca', 13: 'Grape___Leaf_blight',
                14: 'Grape___healthy', 15: 'Orange___Haunglongbing',
                16: 'Peach___Bacterial_spot', 17: 'Peach___healthy',
                18: 'Pepper___Bacterial_spot', 19: 'Pepper___healthy',
                20: 'Potato___Early_blight', 21: 'Potato___Late_blight',
                22: 'Potato___healthy', 23: 'Raspberry___healthy',
                24: 'Soybean___healthy', 25: 'Squash___Powdery_mildew',
                26: 'Strawberry___Leaf_scorch', 27: 'Strawberry___healthy',
                28: 'Tomato___Bacterial_spot', 29: 'Tomato___Early_blight',
                30: 'Tomato___Late_blight', 31: 'Tomato___Leaf_Mold',
                32: 'Tomato___Septoria_leaf_spot', 33: 'Tomato___Spider_mites',
                34: 'Tomato___Target_Spot', 35: 'Tomato___Tomato_Yellow_Leaf_Curl_Virus',
                36: 'Tomato___Tomato_mosaic_virus', 37: 'Tomato___healthy'
            }
    return class_indices

def load_model():
    global model
    if model is None:
        try:
            import tensorflow as tf
            model_path = os.path.join(os.path.dirname(__file__), 'plant_disease_model.h5')
            if os.path.exists(model_path):
                model = tf.keras.models.load_model(model_path)
                print("Model loaded successfully!")
            else:
                print("No trained model found. Using untrained model.")
                model = _build_default_model()
        except Exception as e:
            print(f"Model load error: {e}")
            model = None
    return model

def _build_default_model():
    import tensorflow as tf
    labels = get_class_labels()
    num_classes = len(labels)
    base = tf.keras.applications.MobileNetV2(
        input_shape=(224, 224, 3),
        include_top=False,
        weights='imagenet'
    )
    base.trainable = False
    inputs = tf.keras.Input(shape=(224, 224, 3))
    x = base(inputs, training=False)
    x = tf.keras.layers.GlobalAveragePooling2D()(x)
    x = tf.keras.layers.Dense(256, activation='relu')(x)
    outputs = tf.keras.layers.Dense(num_classes, activation='softmax')(x)
    return tf.keras.Model(inputs, outputs)

def preprocess_image(image_path):
    img = Image.open(image_path).convert('RGB')
    img = img.resize((224, 224))
    img_array = np.array(img) / 255.0
    return np.expand_dims(img_array, axis=0)

def predict_disease(image_path):
    try:
        m = load_model()
        labels = get_class_labels()
        img = preprocess_image(image_path)

        if m is not None:
            predictions = m.predict(img, verbose=0)
            idx = int(np.argmax(predictions[0]))
            confidence = float(predictions[0][idx]) * 100
            label = labels.get(idx, 'Unknown')
        else:
            label = 'Unknown'
            confidence = 0.0

        parts = label.split('___')
        plant_name = parts[0].replace('_', ' ')
        disease_name = parts[1].replace('_', ' ') if len(parts) > 1 else 'Unknown'
        is_healthy = 'healthy' in label.lower()

        return {
            'label': label,
            'plant_name': plant_name,
            'disease_name': disease_name,
            'confidence': round(confidence, 2),
            'is_healthy': is_healthy
        }
    except Exception as e:
        print(f"Prediction error: {e}")
        return {
            'label': 'Unknown',
            'plant_name': 'Unknown',
            'disease_name': 'Could not process image',
            'confidence': 0.0,
            'is_healthy': False
        }
