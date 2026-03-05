# PDF Folder Merger

A lightweight, no-fuss utility that automatically merges all PDF files within a given directory into a single document. 

## ✨ Features
* **Drop-and-Run Execution:** Simply drop the executable into a folder and run it to combine all PDFs present.
* **Smart Output Naming:** Automatically names the resulting file based on the parent folder (e.g., `merged_folder_name.pdf`).
* **Empty Folder Detection:** Safely alerts you with a "no pdf found" message if the directory doesn't contain any PDF files.
* **Standalone Executable:** End-users don't need Python installed to use the compiled `.exe` version.

## 🛠️ Built With
* **Python**
* `os` - Built-in module for file and directory operations.
* [`PyPDF2`](https://pypi.org/project/PyPDF2/) - For reading, manipulating, and merging the PDF files.

## 🚀 Usage

### Using the Executable (.exe)
1. Download or build the `.exe` file.
2. Place the `.exe` file inside the folder containing the PDFs you want to merge.
3. Double-click the `.exe` to run it. 
4. If PDFs are present, your combined file will be generated in the same folder. Otherwise, you'll see a "no pdf found" message.
