# ADGSTUDIOS WebView App - Appium Testing Framework

A comprehensive mobile testing framework for testing Android WebView applications using Appium and Python. This project specifically tests the ADGSTUDIOS WebView app functionality including context switching, page title validation, and HTML content extraction.

## 📱 Project Overview

This testing framework automates mobile app testing for:
- **App Package**: `com.example.adgstudioswebapp`
- **Platform**: Android
- **Testing Framework**: Appium + pytest
- **WebView Testing**: ChromeDriver integration for WebView context switching

## 🛠️ Prerequisites

### Software Requirements
- **Python**: 3.9+ (recommended) or 3.8 with compatible Appium version
- **Node.js**: Latest LTS version
- **Appium Server**: 2.x
- **Android SDK**: With platform tools (adb)
- **Java JDK**: 8 or higher

### Android Setup
- Android Emulator or physical device
- USB Debugging enabled (for physical devices)
- Device/Emulator with Android API level matching your app requirements

## 🚀 Installation & Setup

### 1. Clone and Navigate
```bash
git clone <repository-url>
cd AppiumTesting
```

### 2. Install Python Dependencies
```bash
# For Python 3.9+
pip install -r requirements.txt

# For Python 3.8 (use compatible version)
pip install "appium-python-client==2.11.1" pytest
```

### 3. Install Appium Server
```bash
npm install -g appium
appium driver install uiautomator2
```

### 4. Setup ChromeDriver
The project includes `chromedriver-win64` for WebView testing. Ensure the path in your test configuration matches your setup:
```
chromedriver-win64/
├── chromedriver.exe
├── LICENSE.chromedriver
└── THIRD_PARTY_NOTICES.chromedriver
```

## 📁 Project Structure

```
AppiumTesting/
├── app-debug.apk                    # Android APK file to test
├── test_adgstudios_webview.py      # Main test file
├── startAppium.bat                  # Appium server startup script
├── requirements.txt                 # Python dependencies
├── chromedriver-win64/             # ChromeDriver for WebView testing
│   └── chromedriver.exe
├── .pytest_cache/                  # pytest cache (auto-generated)
├── __pycache__/                    # Python cache (auto-generated)
└── README.md                       # This file
```

## 🔧 Configuration

### Device Configuration
Update the test configuration in `test_adgstudios_webview.py`:

```python
options.set_capability("deviceName", "Android Emulator")     # Your device name
options.set_capability("udid", "emulator-5554")             # Your device UDID
options.set_capability("platformVersion", "13.0")           # Your Android version
```

### App Configuration
Ensure the APK path and app details are correct:
```python
options.set_capability("app", "path/to/your/app-debug.apk")
options.set_capability("appPackage", "com.example.adgstudioswebapp")
options.set_capability("appActivity", ".MainActivity")
```

## 🏃‍♂️ Running Tests

### 1. Start Android Device/Emulator
```bash
# For emulator
emulator -avd <your_avd_name>

# Check connected devices
adb devices
```

### 2. Start Appium Server
```bash
# Using the provided batch file (Windows)
startAppium.bat

# Or manually
appium --allow-insecure=*:chromedriver_autodownload
```

### 3. Run Tests
```bash
# Run all tests with verbose output
python -m pytest -s test_adgstudios_webview.py

# Run specific test
python -m pytest -s test_adgstudios_webview.py::test_webview_title

# Run with detailed output
python -m pytest -v -s test_adgstudios_webview.py
```

## 🧪 Test Features

### Current Test: `test_webview_title`
- ✅ Launches the ADGSTUDIOS WebView app
- ✅ Waits for WebView to load (5-second delay)
- ✅ Lists and prints available contexts
- ✅ Switches from native to WebView context
- ✅ Validates page title contains "ADGSTUDIOS"
- ✅ Extracts and prints complete HTML content
- ✅ Properly manages driver lifecycle with pytest fixtures

### Key Capabilities
- **Context Switching**: Seamlessly switches between native and WebView contexts
- **WebView Automation**: Full web automation capabilities within mobile WebView
- **HTML Content Extraction**: Retrieves complete page source for debugging
- **Flexible Configuration**: Easy device and app configuration management

## 🐛 Troubleshooting

### Common Issues

#### Python Version Compatibility
```bash
# Error: TypeError: 'type' object is not subscriptable
# Solution: Use Python 3.9+ or install compatible Appium version
pip install "appium-python-client==2.11.1"
```

#### Device Connection Issues
```bash
# Check device connection
adb devices

# Restart ADB if needed
adb kill-server
adb start-server
```

#### Appium Server Issues
```bash
# Check Appium installation
appium --version

# Install missing drivers
appium driver install uiautomator2
```

#### WebView Context Issues
- Ensure ChromeDriver version matches your WebView version
- Check that `chromedriverExecutableDir` path is correct
- Verify app has WebView components loaded

### Debug Tips
1. **Increase wait times** if app loads slowly
2. **Check available contexts** with `driver.contexts`
3. **Verify UDID** matches your device: `adb devices -l`
4. **Monitor Appium logs** for detailed error information

## 📊 Test Reporting

Tests output detailed information including:
- Available contexts (NATIVE_APP, WEBVIEW_*)
- Page titles
- Complete HTML content
- Test assertions and results

## 🔮 Future Enhancements

- [ ] Add more WebView interaction tests (clicking, form filling)
- [ ] Implement page object model pattern
- [ ] Add screenshot capture on test failures
- [ ] Create test data management
- [ ] Add parallel test execution support
- [ ] Implement CI/CD pipeline integration

## 📝 Notes

- The project uses pytest fixtures for proper driver management
- ChromeDriver is included for WebView automation
- All paths are configured for Windows environment
- Tests include comprehensive logging for debugging

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add/update tests as needed
5. Submit a pull request

## 📄 License

This project is part of ADGSTUDIOS development and testing infrastructure.

---

**Happy Testing! 🧪📱**