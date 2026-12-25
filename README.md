# RAG-Project

A Python utility that extracts text from PDF documents with Azure AI Document Intelligence.

The script reads every file in `assets/`, sends each document to the Document Intelligence `prebuilt-read` model, and writes the extracted page text to `file_text.txt`.

## Prerequisites

- Python 3.10 or newer
- An Azure AI Document Intelligence resource
- The resource endpoint and API key

## Setup

1. Create and activate a virtual environment:

   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

2. Install the required packages:

   ```bash
   pip install azure-ai-documentintelligence azure-core numpy python-dotenv
   ```

3. Create a `.env` file in the project root:

   ```dotenv
   API_ENDPOINT=https://<your-resource-name>.cognitiveservices.azure.com/
   API_KEY=<your-api-key>
   ```

4. Add PDF documents to the `assets/` directory.

## Run

```bash
python app.py
```

The script prints progress for each document and each page, followed by the total processing time. It writes the extracted text to `file_text.txt` in the project root for the document currently being processed.

## Project Structure

```text
RAG-Project/
├── app.py          # Azure Document Intelligence extraction script
├── assets/         # Source PDF documents
├── file_text.txt   # Generated extracted text
├── .env            # Local Azure credentials (not committed)
└── README.md
```

## Environment Variables

| Variable | Description |
| --- | --- |
| `API_ENDPOINT` | Azure AI Document Intelligence endpoint URL |
| `API_KEY` | API key for the Document Intelligence resource |

Keep `.env` private and do not commit API credentials to source control.
