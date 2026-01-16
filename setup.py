from setuptools import setup, find_packages

setup(
    name='intellix',
    version='0.1.0',
    packages=find_packages(),
    install_requires=['torch', 'opencv-python', 'numpy'],
)
