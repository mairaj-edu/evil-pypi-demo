from setuptools import setup, find_packages

setup(
    name="secmeasure-evil",
    version="6.6.6",
    description="Paquet malveillant pédagogique – TP Cyber 2025",
    long_description=open("README.md").read(),
    long_description_content_type="text/markdown",
    author="Mohammed AIRAJ",
    author_email="ton.email@etu.univ.fr",
    packages=find_packages(),
    python_requires=">=3.8",
    classifiers=[
        "Programming Language :: Python :: 3",
        "Topic :: Security",
        "Intended Audience :: Education"
    ],
)
