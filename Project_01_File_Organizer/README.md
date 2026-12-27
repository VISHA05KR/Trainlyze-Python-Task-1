# **AUTOMATED FILE ORGANIZER \& DIRECTORY SORTER**



##### **Project Overview**



The Automated File Organizer is a Python-based automation tool that organizes files into separate folders based on their file extensions.



It scans a user-provided directory, identifies file types, creates categorized folders automatically, and moves files into their respective folders.



##### &#x20;**Features**



\- Accepts directory paths from users.

\- Automatically identifies file extensions.

\- Categorizes files into five groups.

\- Creates folders automatically.

\- Prevents duplicate filename overwriting.

\- Skips unsupported file types.

\- Displays an execution summary.



##### **File Categories**



| Category | Extensions |

|---|---|

| Images | JPG, JPEG, PNG, GIF, BMP, WEBP |

| Documents | PDF, DOC, DOCX, TXT, PPT, PPTX, XLS, XLSX |

| Audios | MP3, WAV, AAC, FLAC |

| Videos | MP4, MKV, AVI, MOV |

| Installers | EXE, MSI, APK, DEB |



##### **Technologies Used**



\- Python 3

\- OS Module

\- Shutil Module

\- Sys Module



##### **Project Structure**



```text

Project\_01\_File\_Organizer/

│

├── file\_organizer.py

├── README.md

├── requirements.txt

└── screenshots/

```



##### **How to Run**

##### 

1\. Install Python 3.

2\. Download or clone this repository.

3\. Open the project in Thonny or VS Code.

4\. Execute the Python file.



```bash

python file\_organizer.py

```



5\. Enter the directory path when prompted.



##### **Expected Output**



The program automatically creates categorized folders and moves supported files.



Unsupported files remain in the original directory.



Duplicate filenames are renamed to prevent overwriting.



##### **Testing**

##### 

The program was tested using sample files with different extensions.



Test results included:

\- Successful file categorization.

\- Automatic directory creation.

\- Unsupported file detection.

\- Duplicate filename protection.



##### **Author**



Python Programming Internship – Trainlyze



" VISHALINI K "



##### **License**



This project is created for educational and internship purposes.

