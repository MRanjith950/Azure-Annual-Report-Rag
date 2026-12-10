"""
================================================================================
ingestion/upload_pdfs.py  -  PUT THE FOUR PDFs IN BLOB STORAGE
================================================================================


PURPOSE
-------
This file copies our four annual reports from the laptop into Azure Blob
Storage. It is the very first step of ingestion.

data/raw_data/ on the laptop  ──upload──>  Blob Storage, container  : "annualreportragst01"


WHAT PROBLEM DOES IT SOLVE
--------------------------
Right now, the four PDFs exist in only one place: one folder on one laptop.
So only that laptop can build the index. A teammate can't. Another machine
can't. And if the laptop is wiped, the files are gone.

So, we put the files in the cloud. Once they are in Blob Storage, any machine
with the connection string can get the same four files, and build the same
index.


WHERE IT FITS
-------------
upload_pdfs.py   ← YOU ARE HERE: laptop → Blob Storage (run once)
load_pdfs.py       Blob Storage → markdown
chunk.py           markdown → chunks
build_index.py     chunks → embeddings → Azure AI Search
    
WHAT IT NEEDS IN .env
---------------------
AZURE_STORAGE_CONNECTION_STRING   which storage account, and its key
AZURE_STORAGE_CONTAINER           the container name, e.g. annualreportrag01
LOCAL_PDF_DIR                     where the PDFs are on the laptop, e.g. ./data/raw_data
    


HOW TO RUN (from the project folder)
------------------------------------
    python ingestion/upload_pdfs.py

EXPECTED OUTPUT
---------------
Uploading from .../data/raw to container 'annual-reports'

Then open the container in the Azure portal: the four PDFs are there.
Running it again is safe: the files are simply replaced.
================================================================================
"""


import os 





