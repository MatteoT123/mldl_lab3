import wandb
import random

wandb.init(project="mldl_lab3", config={"lr": 0.001, "epochs": 10})

for epoch in range(10):
    train_loss = 1.0 / (epoch + 1) + random.random() * 0.05
    val_acc = 0.5 + epoch * 0.04 + random.random() * 0.02
    wandb.log({"train_loss": train_loss, "val_acc": val_acc, "epoch": epoch})
