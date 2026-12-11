# ai/tic_tac_toe_dataset.py

import torch

from torch.utils.data import Dataset


class TicTacToeDataset(Dataset):

    def __init__(self, samples):

        self.samples = samples

    def __len__(self):

        return len(
            self.samples
        )

    def __getitem__(
        self,
        idx
    ):

        sample = self.samples[idx]

        state = torch.tensor(
            sample["state"],
            dtype=torch.float32
        )

        policy = torch.tensor(
            sample["policy"],
            dtype=torch.float32
        )

        return (
            state,
            policy
        )