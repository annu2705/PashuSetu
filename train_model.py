import tensorflow as tf
from tensorflow.keras import layers, models
import os

# ====== CONFIG ======
DATASET_DIR = "dataset"
IMG_SIZE = (224, 224)
BATCH_SIZE = 16
EPOCHS = 10   # 👈 30 nahi, abhi 10 hi rakho

# ====== LOAD DATA ======
train_ds = tf.keras.preprocessing.image_dataset_from_directory(
    DATASET_DIR,
    image_size=IMG_SIZE,
    batch_size=BATCH_SIZE
)

class_names = train_ds.class_names
print("Classes:", class_names)

# Save labels
with open("model/labels.txt", "w") as f:
    for label in class_names:
        f.write(label + "\n")

# ====== NORMALIZATION ======
normalization_layer = layers.Rescaling(1./255)

train_ds = train_ds.map(lambda x, y: (normalization_layer(x), y))

# ====== MODEL ======
model = models.Sequential([
    layers.Conv2D(32, 3, activation='relu', input_shape=(224, 224, 3)),
    layers.MaxPooling2D(),

    layers.Conv2D(64, 3, activation='relu'),
    layers.MaxPooling2D(),

    layers.Conv2D(128, 3, activation='relu'),
    layers.MaxPooling2D(),

    layers.Flatten(),
    layers.Dense(128, activation='relu'),
    layers.Dense(len(class_names), activation='softmax')
])

model.compile(
    optimizer='adam',
    loss='sparse_categorical_crossentropy',
    metrics=['accuracy']
)

# ====== TRAIN ======
model.fit(train_ds, epochs=EPOCHS)

# ====== SAVE ======
model.save("model/my_model")

print("✅ Model training complete & saved")

