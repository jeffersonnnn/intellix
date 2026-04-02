import os
import shutil

def create_directory(directory: str) -> None:
    if not os.path.exists(directory):
        os.makedirs(directory)

def remove_directory(directory: str) -> None:
    if os.path.exists(directory):
        shutil.rmtree(directory)