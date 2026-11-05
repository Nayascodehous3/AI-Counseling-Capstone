from pathlib import Path
from datasets import load_dataset

dataset = load_dataset("dair-ai/emotion", "split")

data_folder = Path(__file__).resolve().parent / "data"
data_folder.mkdir(exist_ok=True)

for split_name in ["train", "validation", "test"]:
    output_file = data_folder / f"{split_name}.csv"
    dataset[split_name].to_csv(str(output_file))
    print(f"Saved {split_name}: {len(dataset[split_name])} messages")

    # Downloads labeled emotion messages and saves them as separate CSV files for training, validation, and testing.