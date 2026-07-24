import pickle
import customtkinter as ctk
from tkinter import simpledialog

# Load model
with open("model.pkl", "rb") as f:
    model = pickle.load(f)

with open("vectorizer.pkl", "rb") as f:
    vectorizer = pickle.load(f)

# Theme
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

# =========================
# SAMPLE SELECT FUNCTION
# =========================
def choose_sample():
    choice = simpledialog.askstring(
        "Select Sample",
        "Enter type: legit / spam / phishing"
    )

    if not choice:
        return

    choice = choice.lower()

    if choice == "legit":
        sample = """Hi Team,

This is a reminder for our project meeting tomorrow at 12:30 PM.

Please be on time and bring your updates.

Regards,  
Project Coordinator
"""

    elif choice == "spam":
        sample = """Congratulations!!!

You have been selected to earn ₹50,000 daily from home with no investment.

Click now to start earning instantly:
http://easy-money-fast.com

Limited offer!!!
"""

    elif choice == "phishing":
        sample = """Dear Customer,

Your bank account has been temporarily suspended due to suspicious activity.

You must verify your account immediately by logging in using the secure link below:
http://secure-bank-login-verification.com

Failure to verify within 24 hours will result in permanent account closure.

Bank Security Team
"""
    else:
        return

    text_box.delete("1.0", "end")
    text_box.insert("end", sample)


# =========================
# PREDICTION FUNCTION
# =========================
def predict_email():
    email_text = text_box.get("1.0", "end").strip()

    if not email_text:
        result_label.configure(text="Please enter an email")
        return

    input_vec = vectorizer.transform([email_text])

    # ML prediction
    probs = model.predict_proba(input_vec)[0]
    prediction = probs.argmax()
    confidence = probs[prediction] * 100
    confidence_bar.set(confidence / 100)

    # Phishing keywords
    phishing_keywords = [
        "verify", "verification", "login", "log in", "signin", "sign in",
        "password", "credentials", "username",
        "account", "bank", "billing", "payment",
        "update", "confirm", "secure", "security",
        "suspend", "suspended", "restricted", "blocked",
        "urgent", "immediately", "action required",
        "click here", "click below", "link",
        "reset", "recover", "unlock",
        "otp", "one time password",
        "ssn", "social security",
        "invoice", "refund", "transaction",
        "unauthorized", "activity detected"
    ]

    text_lower = email_text.lower()
    detected_keywords = [word for word in phishing_keywords if word in text_lower]

    # Hybrid decision
    if len(detected_keywords) >= 2:
        result = "Phishing Email"
        color = "red"
    else:
        if prediction == 0:
            result = "Legit Email"
            color = "green"
        elif prediction == 1:
            result = "Spam Email"
            color = "yellow"
        else:
            result = "Phishing Email"
            color = "red"

    # Show result
    result_label.configure(
        text=f"{result} ({confidence:.2f}%)",
        text_color=color
    )

    # AI Decision Log
    log_text = f"""
AI Decision Log:
-------------------------
Keywords detected: {', '.join(detected_keywords) if detected_keywords else 'None'}
Model Confidence: {confidence:.2f}%
Final Decision: {result}
"""
    log_box.delete("1.0", "end")
    log_box.insert("end", log_text)


# =========================
# UI SETUP
# =========================
app = ctk.CTk()
app.title("AI Email Threat Detection System")
app.geometry("700x600")

# Title
title = ctk.CTkLabel(
    app,
    text="AI Email Threat Detection System",
    font=("Arial", 20, "bold")
)
title.pack(pady=10)

subtitle = ctk.CTkLabel(
    app,
    text="Hybrid ML + Rule-based Classification",
    font=("Arial", 12)
)
subtitle.pack()

# Input box
text_box = ctk.CTkTextbox(app, width=600, height=200)
text_box.pack(pady=15)

# Buttons
btn_frame = ctk.CTkFrame(app)
btn_frame.pack(pady=5)

analyze_btn = ctk.CTkButton(
    btn_frame, text="Analyze Email", command=predict_email
)
analyze_btn.pack(side="left", padx=10)

sample_btn = ctk.CTkButton(
    btn_frame, text="Try Sample", command=choose_sample
)
sample_btn.pack(side="left", padx=10)

# Result
result_label = ctk.CTkLabel(
    app, text="Prediction: ", font=("Arial", 16)
)
result_label.pack(pady=10)
confidence_bar = ctk.CTkProgressBar(app, width=400)
confidence_bar.set(0)
confidence_bar.pack(pady=5)

# Log box
log_box = ctk.CTkTextbox(app, width=600, height=150)
log_box.pack(pady=10)

# Run app
app.mainloop()