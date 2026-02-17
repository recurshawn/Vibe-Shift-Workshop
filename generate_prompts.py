import csv
import torch
from transformers import T5ForConditionalGeneration, T5Tokenizer

# 1. Logic to get motion_vectors from output.csv
def get_motion_vectors(filename):
    vectors = []
    current_group = []
    with open(filename, mode='r') as file:
        reader = csv.reader(file)
        for row in reader:
            numerical_values = [float(val) for val in row[1:8]]
            current_group.extend(numerical_values)
            if len(current_group) == 21:
                processed_group = []
                for value in current_group:
                    transformed = int((value * 1000) + 12000)
                    clipped = max(0, min(24000, transformed))
                    processed_group.append(clipped)
                vectors.append(processed_group)
                current_group = []
    return vectors

print("Loading FLAN-T5 model...")
# 2. Load the model and tokenizer
model_name = "google/flan-t5-small"
tokenizer = T5Tokenizer.from_pretrained(model_name)
model = T5ForConditionalGeneration.from_pretrained(model_name)

# 3. Get the vectors
motion_vectors = get_motion_vectors("output.csv")

print(f"Generating prompts for {len(motion_vectors)} vectors...\n")

# 4. Feed vectors into the model and generate text
for i, vector in enumerate(motion_vectors):
    # Convert our list of 21 numbers into a 'tensor' (the format the AI needs)
    # We treat these numbers as 'input_ids' directly
    input_ids = torch.tensor([vector])
    
    # The model 'generates' text based on these ID patterns
    output_sequences = model.generate(input_ids=input_ids, max_length=50)
    
    # 5. Decode the result into human-readable text
    prompt = tokenizer.decode(output_sequences[0], skip_special_tokens=True)
    
    print(f"Vector {i+1} Prompt: {prompt}")

print("\nProcessing complete!")
