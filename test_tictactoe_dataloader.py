# test_dataloader.py

from torch.utils.data import DataLoader

from ai.tictactoe_dataset import TicTacToeDataset
from tools.tictactoe_dataset_generator import DatasetGenerator

generator = DatasetGenerator()

print("Generando dataset...")

samples = generator.generate_dataset(100)

print("Dataset generado")

dataset = TicTacToeDataset(
    samples
)
print("Creando dataloader...")

loader = DataLoader(
    dataset,
    batch_size=16,
    shuffle=True
)

print("DataLoader creado")

for states, labels in loader:

    print(states.shape)
    print(labels.shape)

    break