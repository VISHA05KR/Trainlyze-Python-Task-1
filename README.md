# **CUSTOM QR CODE GENERATOR \& ENCODER TOOL**



##### &#x20;**Project Overview**

* The Custom QR Code Generator is a Python-based application that generates QR code images from user-provided text, URLs, and contact information.



* It allows users to customise QR code settings, colours, error correction levels, and output filenames.



##### **Features**

\- Accepts dynamic user input.

\- Generates QR codes for text, URLs, and contact details.

\- Supports QR version selection (1–40) and automatic sizing.

\- Provides four error correction levels: L, M, Q, and H.

\- Supports custom foreground and background colours.

\- Allows custom box size and border configuration.

\- Saves QR codes as PNG images.

\- Automatically creates an output folder.

\- Prevents existing QR images from being overwritten.

\- Displays the generated image resolution and QR version.



##### **Technologies Used**

\- Python 3

\- qrcode

\- Pillow (PIL)

##### 

##### **Installation**



Install the required dependencies:



```bash

pip install -r requirements.txt

```



##### **How to Run**



1\. Open the project folder.

2\. Run `qr\_generator.py`.

3\. Enter the text, URL, or contact information.

4\. Select the error correction level.

5\. Configure the QR version, box size, and border.

6\. Choose foreground and background colours.

7\. Enter the desired filename.

8\. Find the generated QR image inside the `output` folder.



##### **Project Structure**



```text

Project\_02\_QR\_Code\_Generator/

│

├── qr\_generator.py

├── requirements.txt

├── README.md

│

├── output/

│   ├── google\_qr.png

│   └── trainlyze\_qr.png

│

└── screenshots/

&#x20;   ├── successful\_execution.png

&#x20;   ├── qr\_code\_google.png

&#x20;   └── custom\_qr\_code.png

```



##### **Sample Output**

##### 

The application generates customised QR code images in PNG format.



Example:

\- google\_qr.png

\- trainlyze\_qr.png



##### **Learning Outcomes**



\- Understanding Python libraries.

\- Working with QR code generation.

\- Handling dynamic user input.

\- Implementing input validation and error handling.

\- Customising images using Pillow.

\- Managing files and directories in Python.

##### 

##### **Author**



###### **Vishalini K**



##### **Internship**

**Trainlyze** – Python Programming Internship

