from setuptools import find_packages,setup
from typing import List

HYPEN_E_DOT='-e .'

#This function is there to automatically read req from req.txt file.
def get_requirements(file_path:str)->List[str]:
    '''
    this function will return the list of requirements
    '''
    requirements=[]
    with open(file_path) as file_obj:
        requirements=file_obj.readlines()
        requirements=[req.replace("\n","") for req in requirements]

        if HYPEN_E_DOT in requirements:
            requirements.remove(HYPEN_E_DOT)
    
    return requirements

#Details of the project (metadata)
setup(
name='MLPROJECT_E2E',
version='0.0.1',
author='Anirudh',
author_email='anirudh.sharma@rwth-aachen.de',
packages=find_packages(),
install_requires=get_requirements('requirements.txt')
#We can also write the install_requires like install_requires=[ 'numpy', 'pandas']
)
