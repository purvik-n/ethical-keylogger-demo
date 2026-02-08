# Ethical Keylogger Demonstration (Educational)

**WARNING: THIS SOFTWARE IS FOR EDUCATIONAL PURPOSES ONLY.**

![License](https://img.shields.io/badge/license-MIT-blue.svg)
![Python](https://img.shields.io/badge/python-3.8%2B-blue)
![Status](https://img.shields.io/badge/status-educational-yellow)

## 🚨 Ethical Disclaimer & Legal Warning

**READ THIS BEFORE PROCEEDING.**

This project is a **Demonstration of Concept (PoC)** designed to teach cybersecurity students and enthusiasts about:
1.  How keyloggers technically function (input hooking).
2.  The risks associated with malicious keyloggers.
3.  The importance of input security and detection mechanisms.

**RESTRICTIONS & SAFETY FEATURES:**
-   [x] **CONSENT REQUIRED:** The program will NOT run without explicit "YES" from the user.
-   [x] **NO PERSISTENCE:** It does not add itself to startup or hide in the background.
-   [x] **NO NETWORK:** Keylogs are saved LOCALLY to `logs/keylogs.txt` and NEVER transmitted.
-   [x] **STOP ANYTIME:** Pressing `ESC` immediately terminates the logging process.
-   [x] **VISIBILITY:** The terminal window remains open and visible while logging.

**LEGAL NOTICE:**
Using keyloggers to record keystrokes without the owner's knowledge and consent is **ILLEGAL** in most jurisdictions. The author assumes **NO RESPONSIBILITY** for misuse of this code. Use it ONLY on your own machine.

---

## 🧠 How It Works

This tool uses the Python `pynput` library to create a "hook" into the operating system's input stream.

1.  **Hooking:** The program registers a callback function (`on_press`) with the OS input manager.
2.  **Interception:** Every time a key is pressed, the OS sends a signal to the callback.
3.  **Logging:** The program converts the key signal to a string and appends it to a local file.
4.  **Termination:** When `ESC` is detected, the hook is unregistered and the program exits.

**Why is this dangerous in the wrong hands?**
Malicious keyloggers operate similarly but hide their window, send logs to a remote server, and start automatically with Windows. This demonstration strips away those malicious features to focus purely on the *mechanics* of input capture.

---

## 📂 Project Structure

```
ethical-keylogger-demo/
│
├── src/
│   ├── __init__.py
│   └── keylogger.py   # Core logic (Listener class)
│
├── logs/
│   └── keylogs.txt    # Output file (Created at runtime)
│
├── README.md          # You are here
├── requirements.txt   # Dependencies
├── .gitignore         # Security rules
└── main.py            # Entry point (CLI & Consent)
```

---

## 🚀 Installation & Usage

### Prerequisites
-   Python 3.x installed
-   `pip` (Python package manager)

### Steps

1.  **Clone the Repository**
    ```bash
    git clone https://github.com/purvik-n/ethical-keylogger-demo.git
    cd ethical-keylogger-demo
    ```

2.  **Install Dependencies**
    ```bash
    pip install -r requirements.txt
    ```

3.  **Run the Demonstration**
    ```bash
    python main.py
    ```

4.  **Follow On-Screen Instructions**
    -   Read the warning.
    -   Type `YES` to start.
    -   Type some text in any window (Notepad, Browser, etc.).
    -   Press **ESC** to stop.

5.  **View Logs**
    -   Open `logs/keylogs.txt` to see what was captured.

---

## 🛡️ Defense & Mitigation

How can you protect yourself from real keyloggers?

1.  **Virtual Keyboards:** Use on-screen keyboards for sensitive passwords.
2.  **Antivirus/EDR:** Modern AVs detect hooks and suspicious behavior.
3.  **MFA (Multi-Factor Authentication):** Even if a password is stolen, 2FA prevents access.
4.  **Keystroke Encryption:** Specialized software encrypts inputs at the kernel level.

---

## 🤝 Contributing

Contributions are welcome ONLY if they align with the ethical mission.
*   **Allowed:** Code cleanup, better documentation, more safety checks.
*   **BANNED:** Features related to hiding, persistence, networking, or evasion.

---

**Stay Safe. Stay Ethical.**
