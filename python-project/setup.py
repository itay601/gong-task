from setuptools import setup, find_packages

setup(
    name="gong-takehome-exercise",
    version="1.0.0",
    description="Gong In-Office Coding Evaluation - Python Implementation",
    url="https://gong.io",
    packages=find_packages(),
    python_requires=">=3.8",
    install_requires=[],
    extras_require={
        "dev": [
            "pytest>=7.0.0",
        ]
    },
    entry_points={
        "console_scripts": [
            "gong-calendar=io_gong.app:main",
        ],
    },
)
