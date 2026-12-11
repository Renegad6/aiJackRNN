# ai/model_manager.py

import torch


class ModelManager:

    @staticmethod
    def save_model(
        model,
        file_path
    ):

        torch.save(
            model.state_dict(),
            file_path
        )

        print(
            f"Modelo guardado en: "
            f"{file_path}"
        )

    @staticmethod
    def load_model(
        model,
        file_path
    ):

        model.load_state_dict(
            torch.load(
                file_path,
                weights_only=True
            )
        )

        model.eval()

        print(
            f"Modelo cargado desde: "
            f"{file_path}"
        )

        return model