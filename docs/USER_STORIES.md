# Who uses ModelBench and how

ModelBench has no app. Four people still have a journey through it.

## Typist (a Hindi speaker helping out)
Opens a short form, reads what the study is and what is stored, agrees, sees a question in English and Devanagari, and types it the way they would message a friend.
- Done when: about 30 questions take under 15 minutes, no name or contact detail is stored with the answers, and they can ask for their rows to be removed before publication.

## Researcher (running experiments)
Edits one YAML file, runs one command on a free GPU, and reruns the same command after a disconnect.
- Done when: finished rows are never recomputed, and every row records the model revision, seed and code commit.

## Reader (a professor or recruiter)
Opens the README.
- Done when: within two minutes they know the question, what was already known, the current status, and the main figure once there is one.

## Replicator
Clones the repository without a GPU.
- Done when: one command rebuilds every table and figure from the committed raw results.
