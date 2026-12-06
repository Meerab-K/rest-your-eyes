# Rest Your Eyes

A simple Python application for Windows that reminds users to look away from their screens and rest their eyes using the **20-20-20 rule**: every 20 minutes, look at something approximately 20 feet away for at least 20 seconds.

![alt text](imgs/GUI_screenshot1.png)

![alt text](imgs/GUI_screenshot2.png)

![alt text](imgs/GUI_screenshot3.png)

## Setup & Installation

### 1. Customise the application (Optional)

Customise the application GUI to your liking, if desired.

### 2. Install PyInstaller

Open a terminal and run:

```bash
pip install pyinstaller
```

### 3. Navigate to the project directory

In your terminal, navigate to the folder where you cloned the repository.

### 4. Build the application

Run the following command:

```bash
pyinstaller --onefile --windowed --icon=icon.ico --add-data "icon.ico;." RestYourEyes.pyw
```

### 5. Locate the application

Once PyInstaller finishes building, it will create two folders in your project directory: `build` and `dist`, along with a `.spec` file.

Open the `dist` folder to find your standalone application `RestYourEyes.exe`. You can move the generated executable to your preferred location, such as your Desktop.

You can delete the `build` folder and `.spec` file if you no longer need them.