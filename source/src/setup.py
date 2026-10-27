# Copyright Amazon.com, Inc. or its affiliates. All rights reserved.
# SPDX-License-Identifier: Apache-2.0
#
import setuptools

with open("../../README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()


with open("../../VERSION", "r", encoding="utf-8") as version_file:
    version = version_file.read()


setuptools.setup(
    name="cfct",
    version=version,
    author="AWS",
    description="Customizations for Control Tower",
    long_description=long_description,
    url="https://github.com/aws-solutions/aws-control-tower-customizations",
    classifiers=[
        "Programming Language :: Python :: 3.11",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
    ],
    packages=setuptools.find_packages(exclude=["tests"]),
    package_data={"cfct": ["validation/*.yaml"]},
    python_requires=">=3.11",
    install_requires=[
        "yorm==1.6.2",
        "pyyaml==5.4.1",
        "Jinja2==3.1.6",
        "MarkupSafe==2.0.1",  # https://github.com/pallets/jinja/issues/1585
        "requests==2.33.0",
        "markdown_to_json==1.0.0",
        "python-dateutil==2.8.1",
        "boto3==1.34.162",
        "botocore==1.34.162",
        "urllib3>=2.8.0,<3",
        "certifi>=2026.10.19",
    ],
    extras_require={
        "test": [
            "mypy>=1.3.0",
            "mock==4.0.3",
            "moto==5.1.12",
            "pytest-mock==3.5.1",
            "pytest-runner==5.2",
            "uuid==1.30",
            "pytest==9.0.3",
            "attrs>=19.2.0",
            "expecter==0.3.0",
            "pykwalify == 1.8.0",
            "cfn-flip>=1.3.0",
        ],
        "dev": [
            "ipython",
            "isort",
            "ipdb",
            "black",
            "pre-commit",
            "pip",
            "setuptools",
            "virtualenv",
        ],
    }
)
