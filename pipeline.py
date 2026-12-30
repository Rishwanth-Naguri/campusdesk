"""python pipeline.py          upload, then show the credit estimate
python pipeline.py ID --run   adapt that dataset, download it, index it"""
import sys, time
from dotenv import load_dotenv
from adaption import Adaption

load_dotenv()
client = Adaption()
args = [a for a in sys.argv[1:] if a != "--run"]
mapping = {"prompt": "question", "completion": "answer"}

dataset_id = args[0] if args else client.datasets.upload_file("data/faq.csv").dataset_id
print("DATASET_ID =", dataset_id)

while True:
    status = client.datasets.get_status(dataset_id)
    if status.status == "failed":
        sys.exit(f"Import failed: {status.error_data}")
    if status.row_count is not None:
        break
    time.sleep(5)

if "--run" not in sys.argv:
    quote = client.datasets.adapt(dataset_id, column_mapping=mapping, estimate=True)
    print("Estimated credits:", quote.estimated_credits_consumed)
    sys.exit(f"Happy with that? Run: python pipeline.py {dataset_id} --run")

client.datasets.adapt(dataset_id, column_mapping=mapping)
status = client.datasets.wait_for_completion(dataset_id, timeout=3600)
if status.status == "failed":
    sys.exit(f"Adaptive Data failed: {status.error_data}")
client.datasets.download(dataset_id, file_format="csv").write_to_file("data/adapted.csv")
print("Check data/adapted.csv for changed facts.")

client.datasets.index(dataset_id, text_columns=["question", "answer"])
while True:
    index = client.datasets.get_retrieval_index(dataset_id)
    if index.status in ("succeeded", "failed"):
        break
    time.sleep(10)
print("Index:", index.status, index.error or "")
