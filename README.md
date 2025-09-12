# medical-codex-pipeline
Assignment


# Medical Codex Data Pipeline Assignment
Medical Codex Data Pipeline Assignment
Real-World Context
This assignment simulates actual work you'd do as a data engineer or data scientist in healthcare technology. Companies like Epic, Cerner, or health insurance providers maintain exactly these types of data pipelines to ensure their systems have current medical coding standards.

# Scenario
You are a data scientist at a healthcare software company. Your team maintains updated reference lists of medical codexes that are critical for the company's products. These codexes change regularly, so you need to build a robust data pipeline to keep them current.


# Target Medical Codexes

SNOMED CT (US) - Clinical terminology
ICD-10-CM (US) - Diagnosis codes
ICD-10 (WHO) - International diagnosis codes
HCPCS (US) - Healthcare procedure codes
LOINC (US) - Laboratory test codes
RxNorm (US) - Medication codes
NPI (US) - Healthcare provider identifiers

## Assignment Overview
Create Python scripts that can process each medical codex listed below into standardized CSV format. Your pipeline should handle data cleaning, validation, and format conversion for production use.


### Data Sources

- LOINC: https://loinc.org/downloads/
- ICD-10: https://www.cms.gov/medicare/coding-billing/icd-10-codes
- HCPCS: https://www.cms.gov/medicare/coding-billing/hcpcscode
- https://www.nlm.nih.gov/healthit/snomedct/archive.html
https://download.cms.gov/nppes/NPI_Files.html
https://www.nlm.nih.gov/research/umls/rxnorm/docs/rxnormfiles.html
https://icdcdn.who.int/icd10/index.html


### Tools Used
- **Python**: Primary programming language
- **Pandas**: Data manipulation and analysis
- **Jupyter Notebooks**: Interactive data exploration
- **Git/GitHub**: Version control and collaboration
- **VS Code**: Code editor

# .gitignore
Created to exclude raw data files, especially large ones that Github was not enabling to save to the repository, added in *.txt, *.xml, *.zip
# /input
Folder for input files  excluded via .gitignore
# /output
 Folder for output files
# /requirements.txt
Packages that are needed for this assignment
# /Scripts
pPython scripts for each codex
# /utils/common_functions.py
Contains 1 common reusable function 


I began working on this project since last week. Since coding is totally new for me , it was very frustrating ! at times when the code wouldn't work.  On Vs code it was showing 10000 changes , I had deleted a git extension to resolve
this and then the new error was showing "no source
control providers detected". I later reinstalled the git extension. I then reinstalled vs code and then used a new folder for the project. A lot of searching later...9/8

Had spoken with Mo today 9/12  and we agreed to start from scratch, I went to my other pc and re made the git hub repo and will attempt pushing. 

# ERRORS #1 9/10 and 9/9
I was getting this error constantly- 
"The command git push -u origin main failed because you are trying to push a file that is too large for GitHub. The specific file is output/csv/sct2_Description_Full.csv, which is 367.65 MB, exceeding GitHub's 100 MB file size limit. Consulting Google Gemini :

To fix this, you need to use Git Large File Storage (LFS). Git LFS replaces large files in your repository with text pointers, while the actual file content is stored on a remote server, allowing you to bypass GitHub's size limit.

I tried the following Solution: 

Using Git LFS

Install Git LFS: 
Initialize Git LFS: From your project's root directory, run the following command to initialize Git LFS for your repository.
it lfs install

Track the large file: Tell Git LFS to start tracking your large file by specifying its path or a file type. It's often best to track by file extension.

git lfs track "output/csv/sct2_Description_Full.csv"


Add the .gitattributes file: The git lfs track command creates or updates a .gitattributes file. You need to commit this file to your repository.

git push -f origin main

Unfortunately I was only able to push one output file out of the 7 even with all the tries.
***error message***
remote: warning: File output/csv/RXNATOMARCHIVE.csv is 77.66 MB; this is larger than GitHub's recommended maximum file size of 50.00 MB
remote: error: Trace: a41ee08bc3969382752f9d312bbafdd2c673cf518047f7f4b2f4a6d55cad745a
remote: error: See https://gh.io/lfs for more information.
remote: error: File output/csv/sct2_Description_Full.csv is 367.65 MB; this exceeds GitHub's file size limit of 100.00 MB
remote: error: GH001: Large files detected. You may want to try Git Large File Storage - https://git-lfs.github.com.  
To https://github.com/jphilip86/medical-codex-pipeline.git
 ! [remote rejected] main -> main (pre-receive hook declined)
error: failed to push some refs to 'https://github.com/jphilip86/medical-codex-pipeline.git'

# ERROR #2
If I moved the utils folder with common_functions.py into the root folder the scripts fail to save as cvs output
Traceback (most recent call last):
  File "c:\Users\jaison\Downloads\REPOS\medical-codex-pipeline\scripts\loinc_processor.py", line 4, in <module>
    from utils.common_functions import save_to_formats
ModuleNotFoundError: No module named 'utils.common_functions'

However if I keep the utils folder inside the scripts folder then the save to csv function works and i dont get the error of module not found. 

Update : Finally it worked after adding import os and sys to show the path to the folder 

# ERROR 3 I am able to git add and commit but cant git push

(.venv) PS C:\Users\jaison\Downloads\REPOS\medical-codex-pipeline> git push --set-upstream origin main
Uploading LFS objects: 100% (2/2), 386 MB | 0 B/s, done.
Enumerating objects: 43, done.
Counting objects: 100% (43/43), done.
Delta compression using up to 32 threads
Compressing objects: 100% (28/28), done.
Writing objects: 100% (43/43), 39.98 MiB | 16.25 MiB/s, done.
Total 43 (delta 12), reused 39 (delta 10), pack-reused 0 (from 0)
remote: Resolving deltas: 100% (12/12), done.
remote: error: Trace: c8fa6661bb02807e10393150e0a7c52b9c72fe186c3ff6d375d69c419f1edb23
remote: error: See https://gh.io/lfs for more information.
remote: error: File output/csv/sct2_Description_Full.csv is 367.65 MB; this exceeds GitHub's file size limit of 100.00 MB
remote: error: GH001: Large files detected. You may want to try Git Large File Storage - https://git-lfs.github.com.
To https://github.com/jphilip86/medical-codex-pipeline.git
 ! [remote rejected] main -> main (pre-receive hook declined)
error: failed to push some refs to 'https://github.com/jphilip86/medical-codex-pipeline.git'

UPDATE:9/12 I was able to start a new repo on  my other machine, then clone it in vscode.Then was able to run the code and did git push . However the out put folders were not being pushed and I could only manage to push 1 out of 7 output folders. Sorry!


# ERROR 4 9/10
I was having a hard time with NPI data as it showed " unable to process due to memory restrictions" due to the massive CSV file loading into memory all at once, which was causing a memory allocation failure. The pandas portion of the  code was not crashing because it was limited to reading only 1000 rows using the nrows parameter. However,  polars code was attempting to load the entire npidata_pfile_20050523-20250810.csv file, which was too large for the  system's RAM.


# ERROR 5
While attempting to push the  process was taking too long
I increased  Git's HTTP Post Buffer by increasing the size of the HTTP buffer on local machine allowing Git to send more data in a single request, which can prevent timeouts.
git config --global http.postBuffer 524288000
This command sets the buffer to 500 MB (524,288,000 bytes)

# TAKEAWAY
I have developed a greater understanding of the power of these programs though there's much to learn, I have processed output for all files but was unable to push them except for one file, I was able to uload 4 files.
