"""
================================================================================
AZURE PIPELINE - EVERY SETTING IN ONE FILE
================================================================================

This is the Azure version of the annual-report pipeline. It is a separate
project: it shares no code with the OpenAI/Chroma version, and nothing here
changes how that version runs.

Every Azure service the pipeline talks to is configured here:

    Azure OpenAI                     writes answers, embeds text, runs checks
    Azure AI Search                  stores the chunks, searches, reranks
    Azure Blob Storage               holds the PDFs in the cloud

PDFs are turned into markdown locally with PyMuPDF4LLM (free), not with
Azure Document Intelligence (billed per page -- too costly for these reports).

Secrets (keys, endpoints) are NOT written here. They are read from a .env file
in this folder. Copy .env.example to .env and fill it in -- or run
azure_setup/provision.sh, which prints the values for you.
================================================================================
"""


import os                                   # os.getenv reads environment variables
from pathlib import Path                    # Path builds file paths that work on every OS
from dotenv import load_dotenv              # load_dotenv copies .env values into the environment

# ==============================================================================
# SECTION 1 - FOLDERS
# ==============================================================================
