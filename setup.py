"""Setup script for GEO Auditor."""

from setuptools import setup, find_packages
from pathlib import Path

# Read README
this_directory = Path(__file__).parent
long_description = (this_directory / "README.md").read_text(encoding='utf-8')

setup(
    name="geo-auditor",
    version="0.1.0",
    author="GEO Auditor Contributors",
    description="A tool to assess Generative Engine Optimization readiness",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/msiroya21/geo-auditor",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 3 - Alpha",
        "Intended Audience :: Developers",
        "Topic :: Software Development :: Libraries :: Python Modules",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
    ],
    python_requires=">=3.8",
    install_requires=[
        "requests>=2.31.0",
        "beautifulsoup4>=4.12.0",
        "rank-bm25>=0.2.2",
        "sentence-transformers>=2.2.0",
        "numpy>=1.24.0",
        "streamlit>=1.28.0",
        "pandas>=2.0.0",
        "plotly>=5.24.0", 
    ],
    entry_points={
        'console_scripts': [
            'geo=cli.geo:main',
        ],
    },
)
