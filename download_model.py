from huggingface_hub import snapshot_download

repo_id = "togethercomputer/LLaMA-2-7B-32K"
local_dir = r"C:\Users\bsson\Desktop\New_folder\Generative_ai_projects\Project_2_Youtube_Video_Summarizier\models\llama2-7b-32k"

snapshot_download(repo_id=repo_id,
                  local_dir=local_dir,
                  resume_download=True)

print("✅ Model downloaded to:", local_dir)
