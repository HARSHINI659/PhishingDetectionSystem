import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from tensorflow.keras.preprocessing.text import Tokenizer
from tensorflow.keras.preprocessing.sequence import pad_sequences
from tensorflow.keras.models import Model
from tensorflow.keras.layers import Input, Embedding, Conv1D, MaxPooling1D, Flatten, Dense, Dropout
import pickle

df = pd.read_csv("combined_dataset_new.csv") 
df = df[['url', 'label']].dropna()
df['url'] = df['url'].astype(str)

X = df['url']
y = df['label']

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, stratify=y, random_state=42W
)

MAX_LEN = 200
tokenizer = Tokenizer(char_level=True, oov_token='UNK')  
tokenizer.fit_on_texts(X_train)

def encode_urls(urls):
    seq = tokenizer.texts_to_sequences(urls)
    return pad_sequences(seq, maxlen=MAX_LEN, padding='post')

X_train_seq = encode_urls(X_train)
X_test_seq = encode_urls(X_test)
vocab_size = len(tokenizer.word_index) + 1
with open('tokenizer.pkl', 'wb') as f:
    pickle.dump(tokenizer, f)
inputs = Input(shape=(MAX_LEN,))
x = Embedding(input_dim=vocab_size, output_dim=128)(inputs)
x = Conv1D(64, 3, activation='relu', padding='same')(x)
x = Conv1D(64, 3, activation='relu', padding='same')(x)
x = MaxPooling1D(2)(x)
x = Conv1D(128, 3, activation='relu', padding='same')(x)
x = Conv1D(128, 3, activation='relu', padding='same')(x)
x = MaxPooling1D(2)(x)
x = Flatten()(x)
x = Dense(128, activation='relu')(x)     
x = Dropout(0.5)(x)
outputs = Dense(1, activation='sigmoid')(x)

cnn_model = Model(inputs=inputs, outputs=outputs)
cnn_model.compile(optimizer='adam', loss='binary_crossentropy', metrics=['accuracy'])


cnn_model.fit(X_train_seq, y_train, validation_data=(X_test_seq, y_test), epochs=7, batch_size=128, verbose=2)


cnn_model.save("stacked_cnn_model.keras")

feature_extractor = Model(inputs=cnn_model.input, outputs=cnn_model.layers[-2].output)  # 128 features
X_train_cnn = feature_extractor.predict(X_train_seq, verbose=0)
X_test_cnn = feature_extractor.predict(X_test_seq, verbose=0)


np.save("X_train_cnn.npy", X_train_cnn)
np.save("X_test_cnn.npy", X_test_cnn)
np.save("y_train.npy", y_train)
np.save("y_test.npy", y_test)

print("✅ CNN features saved. Shape:", X_train_cnn.shape)
