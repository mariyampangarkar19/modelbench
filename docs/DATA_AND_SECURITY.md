# Data, privacy and security rules

This repository is public. Anything committed stays in its history.

## People who type questions
- Tell them what is collected, that it will be published, and how to withdraw before publication. Record their yes outside this repository.
- Store a code (`t01`), never a name, phone number or email. Keep the code-to-person list off GitHub.
- Use factual questions only. No personal, medical or financial details, and no copied chat messages.
- Raw form exports stay in `datasets/private/`, which git ignores. Read them through before committing a cleaned copy.

## Secrets and downloads
- Keep the Hugging Face token in Colab or Kaggle secrets, never in a cell or a file.
- Clear notebook outputs before committing.
- Pin each model to a revision hash. Load `safetensors` weights and leave `trust_remote_code` off.
- Pin package versions once the first pilot runs.

## Reuse
- Record the licence of every question set and model before using it. Publish only what the licence allows.
