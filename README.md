# stellarx_remote

A Python standalone application designed for the remote control of **StellarX** systems. 

Powered by the **`stxlib`** networking library, it utilizes the **`StellarXControlClient`** to establish a robust JSON-RPC connection. The client automatically discovers and maps remote commands into native Python methods, providing a seamless and highly intuitive control interface.

## 🌟 Key Features

* **Dynamic Command Binding:** Automatically adapts to the connected StellarX's capabilities on the fly.
* **Reliable RPC:** Thread-safe, robust JSON-RPC 2.0 communication over TCP.
* **Zero Hardcoding:** No predefined API endpoints required.

## 📦 Installation

To set up the application, clone this repository and install the required `stxlib` dependency directly into the project.

```bash
# 1. Clone the main repository
git clone [https://github.com/Sodero-labs/stellarx_remote.git](https://github.com/Sodero-labs/stellarx_remote.git)
cd stellarx_remote

# (Recommended) Create and activate a virtual environment
python -m venv .venv
source .venv/bin/activate  # On Windows use: .venv\Scripts\activate

# 2. Clone the underlying stxlib library
git clone [https://github.com/Sodero-labs/stxlib.git](https://github.com/Sodero-labs/stxlib.git)

# 3. Install stxlib 
# For standard use:
pip install ./stxlib

# (Optional) For development/editable mode:
# pip install -e ./stxlib
```

## 🚀 Usage

The core proxy logic is located in `stellarx_remote.py`. An out-of-the-box example is provided to demonstrate how to instantiate the client and execute commands.

1. Open `examples/example_servo_control.py`.
2. Update the `SERVER_IP` variable to match your StellarX's actual IP address:
   ```python
   SERVER_IP = '10.0.0.1' 
   ```
3. Execute the script:
   ```bash
   python examples/example_servo_control.py
   ```

## 📂 Project Structure

* `stellarx_remote.py`: Contains the core `StellarXControlClient` class.
* `examples/`: Practical scripts for quick integration and testing.
* `stxlib/`: The core communication library (cloned during installation).

## 📄 License

This project is licensed under the MIT License. Copyright (c) 2026 Sodero Inc.