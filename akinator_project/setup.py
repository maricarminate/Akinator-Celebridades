"""
Setup configuration for Akinator de Celebridades
"""

from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="akinator-celebridades",
    version="2.0.0",
    author="Projeto Akinator",
    description="Um jogo que adivinha celebridades usando IA",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/seu-usuario/akinator-celebridades",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Education",
        "Topic :: Games/Entertainment",
        "Topic :: Scientific/Engineering :: Artificial Intelligence",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
    ],
    python_requires=">=3.8",
    install_requires=[
        "pandas>=2.0.0",
        "matplotlib>=3.7.0",
        "seaborn>=0.12.0",
        "numpy>=1.24.0",
    ],
    entry_points={
        "console_scripts": [
            "akinator=src.akinator:main",
        ],
    },
    include_package_data=True,
    package_data={
        "": ["data/*.csv"],
    },
)
