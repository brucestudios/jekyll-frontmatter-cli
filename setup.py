from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="jekyll-frontmatter-cli",
    version="1.0.0",
    author="Bruce Fang",
    author_email="henshao.fang@outlook.com",
    description="A command-line utility for managing frontmatter in Jekyll markdown files",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/brucestudios/jekyll-frontmatter-cli",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.6",
        "Programming Language :: Python :: 3.7",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
    ],
    python_requires=">=3.6",
    install_requires=[
        "PyYAML>=5.4",
    ],
    entry_points={
        "console_scripts": [
            "jekyll-frontmatter=jekyll_frontmatter:main",
        ],
    },
)