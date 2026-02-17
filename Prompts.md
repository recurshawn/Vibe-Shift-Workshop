The first step is to create a script that generates "fake" sensor data so you have something to work with immediately.

**Prompt 1:**
"I want to start a new Python project that converts sensor data into AI-generated art. First, write a script called `simulate_sensors.py`. This script should create a file named `output.csv`.
Each row in the CSV should have a timestamp followed by a string of 7 random decimal values (representing motion sensors like accelerometers).
The values should mostly range between -2.0 and 2.0.
The 7th value should be an integer between 60 and 70.
Generate 100 rows of data.
Keep the code simple and add comments explaining what each part does so a non-coder can understand it. Install and set up the Python environment and any packages needed automatically"

----

Now that you have data, you need to process it. The original logic rounds and "clips" these values to ensure they work as "word IDs" for a language model.

**Prompt 2:**
"Now, create a script called `process_motion.py`. This script needs to read `output.csv` and transform the data into numerical vectors that a language model can understand.
Please implement this logic:
Read the CSV and extract the 7 numerical values from each row.
For every set of 3 rows, combine them into one long list (total of 21 values).
Transform each value using this formula: `rounded_value = (value * 1000) + 12000`.
'Clip' the results so that no number is smaller than 0 or larger than 24,000.
Store these processed groups of numbers in a list called `motion_vectors`.
Explain how this transformation makes the 'messy' sensor data readable for an AI."

---

This is where the magic happens: turning those 21 numbers into a text "story" using a pre-trained model.

**Prompt 3:**
"Create a script called `generate_prompts.py` that uses the `google/flan-t5-small model` from the Hugging Face library.
This script should:
Use the motion_vectors created in the previous step.
Feed each vector (the 21 numbers) into the FLAN-T5 model as 'input_ids'.
Tell the model to 'generate' a sequence of text based on those IDs.
Decode the result into human-readable text strings (these will be our image prompts).
Print out the resulting prompts.
Make sure to install the necessary libraries like `torch` and `transformers` using `pip`. I won't be able to manually do this."

----
[SKIP THIS FOR THE WORKSHOP]

Finally, use the generated text to create images using Stable Diffusion.

**Prompt 4:**
"Finally, create a script called `image_generator.py`. This script should take the text prompts generated in the last step and feed them into a Stable Diffusion model (specifically `runwayml/stable-diffusion-v1-5`).
The script should:
Load the Stable Diffusion pipeline.
For each text prompt, generate an image.
Save each image as a PNG file (e.g., `motion_art_1.png`).
Since I might not have a powerful graphics card (GPU), add a check to run it on the CPU if a GPU isn't available, and warn me that it might be slow."
