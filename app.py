from azure.core.credentials import AzureKeyCredential
from azure.ai.documentintelligence import DocumentIntelligenceClient
from azure.ai.documentintelligence.models import AnalyzeDocumentRequest
import numpy as np
from dotenv import load_dotenv
import os
import time
from pathlib import Path

load_dotenv(dotenv_path=".env", override=True)

API_ENDPOINT = os.getenv("API_ENDPOINT")
API_KEY = os.getenv("API_KEY")

ASSET_FOLDER_PATH = Path("assets")

def format_bounding_box(bounding_box):
    if not bounding_box:
        return "N/A"
    reshaped_bounding_box = np.array(bounding_box).reshape(-1, 2)
    return ", ".join(["[{}, {}]".format(x, y) for x, y in reshaped_bounding_box])

def analyze_read(file):
    document_intelligence_client  = DocumentIntelligenceClient(endpoint=API_ENDPOINT, credential=AzureKeyCredential(API_KEY)) # type: ignore

    with open(file, "rb") as pdf:
        poller = document_intelligence_client.begin_analyze_document("prebuilt-read", body=pdf)
        result = poller.result()

        page_text = []
        for page in result.pages:
            print("----Analyzing Read from page #{}----".format(page.page_number))
            page_text.append(
                "\n".join(line.content for line in (page.lines or []))
            )
            
    print("----------------------------------------")
    output_file = "file_text.txt"
    with open(output_file, "w", encoding="utf-8") as f:
        f.write("\n\n".join(page_text))


if __name__ == "__main__":

    start_time = time.time()

    for file in ASSET_FOLDER_PATH.iterdir():
        print(f"\nFile name: {file.name}")
        analyze_read(file)

    end_time = time.time() - start_time

    print(f"\nend_time: {end_time}")