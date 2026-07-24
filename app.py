import pickle

with open("model.pkl", "rb") as f:
    model = pickle.load(f)

with open("vectorizer.pkl", "rb") as f:
    vectorizer = pickle.load(f)

while True:
    print("\nPaste your email (type 'END' on a new line to finish or 'exit' to quit):")

    lines = []
    while True:
        line = input()

        if line.lower() == "exit":
            exit()

        if line == "END":
            break

        lines.append(line)

    user_input = " ".join(lines)

    input_vec = vectorizer.transform([user_input])
    prediction = model.predict(input_vec)[0]

    print("\n--- RESULT ---")

    if prediction == 0:
        print("Legit Email")
    elif prediction == 1:
        print("Spam Email")
    else:
        print("Phishing Email")