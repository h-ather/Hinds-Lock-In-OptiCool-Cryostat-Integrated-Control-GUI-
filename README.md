# Hinds & OptiCool Integrated Control GUI

## Overview

This application provides a unified graphical interface for controlling and monitoring two key laboratory instruments:

1. **Hinds Lock-In Amplifier** - A precision lock-in detector for measuring AC signals with high sensitivity
2. **Quantum Design OptiCool Cryostat** - A cryogenic system for controlling temperature and magnetic field

The GUI enables users to perform advanced measurements such as **MOKE (Magneto-Optical Kerr Effect)** and **RMCD (Resonant Magneto-Chiral Dichroism)** experiments by simultaneously controlling the cryostat while acquiring lock-in detector data. All measurements can be automatically logged and visualized in real-time.

---

## Features

### Device Control
- **Hinds Lock-In Amplifier Control:**
  - Set AC gain (0-15 dB in 3 dB steps)
  - Set time constant (4 ms to 516 ms)
  - Adjust phase angle
  - Set DAC output voltage
  - Auto-phase and clear auto-phase functions
  - Select reference frequency mode (1F or 2F)

- **OptiCool Cryostat Control:**
  - Set magnetic field (any value the cryostat supports)
  - Set temperature (any value from room temperature down to cryogenic temperatures)
  - Real-time display of current field and temperature

### Data Acquisition
- **Real-time Measurements Display:**
  - Magnetic field (Oe)
  - Temperature (K)
  - Lock-in magnitude (R) in Volts
  - X and Y components
  - Phase angle (Theta) in degrees
  - DC component
  - Frequency (Hz)

- **Live Plotting:**
  - Three real-time plots showing magnitude, phase, and DC component vs. time
  - Automatic axis scaling
  - Up to 100 points displayed simultaneously

### Automated Sweeps
- **Magnetic Field Sweep:**
  - Specify initial field, final field, and step size
  - Configure number of data points to average at each field value
  - Automatic data collection across the sweep range
  - Real-time plot updates during sweep
  - Optional automatic logging to CSV file

### Data Logging
- **Manual Logging:** Start/stop logging at any time to record current measurements
- **Auto-logging with Sweep:** Automatically log data during field sweeps
- **CSV Export:** All data saved in standard CSV format for easy analysis

---

## Installation & Setup

### Prerequisites
You will need the following installed on your computer:
- Python 3.7 or higher
- Required Python packages (see Installation Instructions below)

### Step 1: Install Python Packages

Open a terminal (PowerShell on Windows) and run:

```powershell
pip install multipyvu matplotlib pyserial
```

These packages provide:
- `multipyvu` - Communication with OptiCool cryostat
- `matplotlib` - Real-time plotting functionality
- `pyserial` - COM port communication with Hinds amplifier

### Step 2: Download Signaloc DLL

The Hinds Lock-In Amplifier requires a specific DLL file to communicate with the device:

1. Navigate to the `Signaloc DLL` folder included with this application
2. Copy the `Signaloc_DLL64.dll` file to a known location on your computer
3. You will need this path for configuration (see Step 3 below)

**Note:** The DLL file is provided in the `Signaloc DLL` folder within this project directory.

### Step 3: Configure the Script

Before running the application, you must edit the script to specify:

1. **Hinds COM Port Number**
2. **Signaloc DLL File Location**
3. **OptiCool IP Address**

#### How to Edit:

1. Open the Jupyter Notebook or Python script in your text editor
2. Find the following three lines and replace the placeholder text:

**A. Signaloc DLL File Path:**

Look for this line in the `HindsLockIn.__init__()` method (around line 54-55):

```python
self.hll = ctypes.WinDLL("[enter file location for .dll file]")
print("Signaloc_DLL64.dll loaded successfully from [enter file location for .dll file].")
```

Replace `[enter file location for .dll file]` with the actual path to your DLL file. For example:

```python
self.hll = ctypes.WinDLL("C:\\Users\\YourUsername\\Documents\\Signaloc_DLL64.dll")
print("Signaloc_DLL64.dll loaded successfully from C:\\Users\\YourUsername\\Documents\\Signaloc_DLL64.dll.")
```

**B. Hinds COM Port:**

Look for the `__init__` method parameter in the `HindsLockIn` class (around line 42):

```python
def __init__(self, port_num=3):
```

The `port_num=3` means the script tries to connect to COM3 by default. Change `3` to match your Hinds device's COM port. For example, if your device is on COM5:

```python
def __init__(self, port_num=5):
```

**Tip:** You can check which COM port your device is using:
- Windows: Device Manager → Ports (COM & LPT)
- Look for "USB Serial Port" or the Hinds device name
- Note the COM number (e.g., COM3, COM5)

**C. OptiCool IP Address:**

Look for this line in the `_create_widgets()` method (around line 299):

```python
self.opticool_ip_entry.insert(0, "[enter default IP here]")
```

Replace `[enter default IP here]` with your OptiCool system's IP address. For example:

```python
self.opticool_ip_entry.insert(0, "192.168.1.100")
```

**Note:** The OptiCool IP can also be changed in the GUI at runtime, so if you're unsure, you can leave it as a placeholder and enter it when prompted.

---

## Usage Guide

### Starting the Application

1. **Jupyter Notebook:**
   - Open the notebook file in Jupyter Notebook or JupyterLab
   - Run the cell containing the script
   - The GUI window will appear

2. **Python Script:**
   - Save the code as a `.py` file
   - Open terminal/PowerShell
   - Navigate to the folder containing the script
   - Run: `python script_name.py`

### Step-by-Step Usage

#### 1. Connect Devices

**Connecting Hinds Lock-In Amplifier:**
1. Ensure the Hinds device is powered on and connected via USB/COM port
2. In the "Connections" frame, the COM port dropdown should show available ports
3. Select the correct COM port (default is COM3)
4. Click "Connect Hinds"
5. The button should gray out and "Disconnect Hinds" becomes active

**Connecting OptiCool Cryostat:**
1. Ensure OptiCool is powered on and remote connection is enabled on the server PC
2. In the "Connections" frame, enter the OptiCool IP address
3. Click "Connect OptiCool"
4. The buttons should change state when connected

#### 2. Configure Lock-In Parameters (Optional)

In the "Hinds Controls" frame:
- Set AC Gain (higher values = more sensitive)
- Set Time Constant (longer = more filtering/slower response)
- Adjust Phase if needed (usually 0°)
- Set DAC output voltage if controlling an external device
- Use "Auto Phase" for automatic phase optimization

#### 3. Real-Time Monitoring

- The "Data Control & Display" frame shows live measurements:
  - Temperature and Field from OptiCool
  - R, X, Y, DC, Theta (Phase), and Frequency from lock-in
  - Three plots updating in real-time

- Click "Auto Refresh: ON" to continuously update displays and plots
- This is useful for optimizing your experimental setup

#### 4. Perform a Manual Field Sweep

1. In the "OptiCool Direct Control" frame:
   - Set a specific magnetic field value and click "Set Field"
   - Set a temperature and click "Set Temp" to control cryostat

2. OR, for automated sweeps, use the "Magnetic Field Sweep" frame:
   - **Initial (Oe):** Starting field value (e.g., 0)
   - **Final (Oe):** Ending field value (e.g., 1000)
   - **Step (Oe):** Field increment at each step (e.g., 100)
   - **N data points:** Number of measurements to average at each field (e.g., 10)
   - Click "Start Sweep" to begin
   - Click "Start Sweep" again to stop midway

#### 5. Log Data

**Manual Logging (without sweep):**
1. Click "Start Logging"
2. Select a location and filename (e.g., `measurement_2024.csv`)
3. Data will be written continuously as you take measurements
4. Click "Stop Logging" when done

**Automatic Logging with Sweep:**
1. Click "Sweep & Log"
2. Select a location and filename
3. The sweep will begin automatically and log all data
4. Logging stops when the sweep completes

#### 6. Data Export

All logged data is automatically saved in CSV format with the following columns:
- **Timestamp:** Seconds since log start
- **Magnetic Field (Oe):** OptiCool field measurement
- **Temperature (K):** OptiCool temperature
- **R:** Lock-in magnitude
- **X, Y:** Lock-in quadrature components
- **Theta (deg):** Lock-in phase angle
- **DC:** Lock-in DC component
- **Frequency (Hz):** Reference frequency

You can open these files in Excel, Python, Matplotlib, or any data analysis software.

---

## Troubleshooting

### "Signaloc_DLL64.dll not found"
- **Cause:** The DLL file path is incorrect
- **Solution:** 
  - Verify the path in the script matches the actual location of the DLL
  - Use absolute path with double backslashes (e.g., `C:\\Users\\...\\Signaloc_DLL64.dll`)
  - Ensure the file is not corrupted (check file size matches original)

### "Failed to connect to OptiCool"
- **Cause:** IP address is incorrect or OptiCool is not ready
- **Solution:**
  - Verify OptiCool IP address with the instrument
  - Check that remote connection is enabled on OptiCool server PC
  - Ensure network connectivity to OptiCool
  - Try pinging the IP: `ping 192.168.x.x`

### "No COM ports found"
- **Cause:** Hinds device is not connected or drivers are missing
- **Solution:**
  - Check USB/serial connection to Hinds device
  - Verify device appears in Windows Device Manager
  - Install appropriate USB drivers for your Hinds device
  - Try different USB ports

### Sweep is not starting
- **Cause:** Both devices may not be connected
- **Solution:**
  - Ensure "Connect Hinds" shows Disconnect button (device connected)
  - Ensure "Connect OptiCool" shows Disconnect button (device connected)
  - Check console output for error messages

### Plots not updating during measurements
- **Cause:** Auto Refresh may be disabled or device not connected
- **Solution:**
  - Click "Auto Refresh: ON"
  - Verify both devices are connected

### Data not being logged
- **Cause:** Auto Refresh may be disabled or logging not started
- **Solution:**
  - Turn on "Auto Refresh" to start measurements
  - Click "Start Logging" and select a file
  - Verify write permissions to the selected folder

---

## Technical Details

### System Architecture

The application uses the following architecture:

- **Main GUI Thread:** Handles all user interactions and display updates
- **Sweep Worker Thread:** Executes field sweeps in background to keep GUI responsive
- **Thread Lock (Mutex):** Synchronizes OptiCool access between threads

### COM Port Communication

- The script automatically scans available COM ports
- Default is COM3 (configurable)
- Baud rate and other serial parameters are set by the Signaloc DLL

### OptiCool Connection

- Uses MultiPyVu library for network communication
- Requires remote connection enabled on OptiCool server
- IP address can be changed at runtime without restarting

### Plot Update Rate

- Auto Refresh: Updates every 1 second
- Sweep: Updates with each field step
- Maximum 100 points displayed to maintain performance

---

## FAQ

**Q: Can I change devices without restarting the application?**
A: Yes, you can disconnect and reconnect devices using the "Disconnect" buttons and then reconnect.

**Q: What if I don't know my OptiCool IP address?**
A: You can try common local network addresses (192.168.1.x) or check your network configuration. The field will accept any IP at runtime, so you can experiment safely.

**Q: Can I run this on a Mac or Linux?**
A: The Hinds DLL is Windows-only, so the application will only work on Windows. However, you could theoretically use the OptiCool portion on Mac/Linux if you modify the code.

**Q: How long can I run sweeps for?**
A: Sweeps can run indefinitely (until you reach the final field or run out of disk space for logging).

**Q: Can I modify the plots to show different measurements?**
A: Yes, the plotting code is in the `_setup_plot()` method. You can modify it to display X, Y, or other measurements.

---

## Support & Contact

For issues or questions:
1. Check the Troubleshooting section above
2. Review the in-code comments for technical details
3. Check the console output for error messages
4. Verify your hardware connections and software configuration

---

## License & Attribution

This software interfaces with:
- **Hinds Instruments** - Lock-in amplifier and Signaloc DLL
- **Quantum Design** - OptiCool cryostat and MultiPyVu library

Ensure you have proper licenses and permissions for all hardware and software used.

---

## Version History

- **Version 1.0** - Initial release
  - Hinds lock-in control and measurement
  - OptiCool field and temperature control
  - Automated field sweep with data logging
  - Real-time plotting and data export
