from setuptools import find_packages, setup
from typing import List

def get_requirements():
    requirement_list = []
    
    try:
        with open('requirements.txt') as file:
            lines = file.readlines()
            for line in lines:
                requirement = line.strip()

                if requirement and requirement != "-e .":
                    requirement_list.append(requirement)

    except FileNotFoundError:
        print("requirement.txt not found")
    
    return requirement_list
# print(get_requirements())

setup(
    name = 'Network Security',
    version = "0.0.1",
    author_email = "sharlaksh584@gail.com",
    packages = find_packages(),
    install_requirements = get_requirements()
)
