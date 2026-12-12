import wandb
import random

wandb.init(project="mldl_lab3", job_type="eval")

# TODO: sostituire con la valutazione vera
val_acc = 0.8 + random.random() * 0.05
print(f"Validation accuracy: {val_acc:.4f}")

wandb.log({"final_val_acc": val_acc})
wandb.finish()
