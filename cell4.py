def create_prompt_formats(sample):
   """
   Format various fields of the sample ('instruction','output')
   :param sample: input data
   """
   INTRO_BLURB = "Instruct: Below is an instruction that describes a task. Write a response that appropriately completes the request."
   INSTRUCTION_KEY = "Input: Please Summarize the below conversation."
   RESPONSE_KEY = "Output:"
   
   blurb = f"\n{INTRO_BLURB}"
   instruction = f"{INSTRUCTION_KEY}"
   input_context = f"{sample['dialogue']}" if sample["dialogue"] else None
   response = f"{RESPONSE_KEY}\n{sample['summary']}"
   
   parts = [part for part in [blurb, instruction, input_context, response] if part]
   formatted_prompt = "\n\n".join(parts)
   sample["text"] = formatted_prompt
   return sample