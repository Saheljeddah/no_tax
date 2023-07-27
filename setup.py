from setuptools import setup, find_packages

with open("requirements.txt") as f:
	install_requires = f.read().strip().split("\n")

# get version from __version__ variable in no_tax/__init__.py
from no_tax import __version__ as version

setup(
	name="no_tax",
	version=version,
	description="Hide tax fields",
	author="Peniel Technology LLC",
	author_email="developer@penieltech.com",
	packages=find_packages(),
	zip_safe=False,
	include_package_data=True,
	install_requires=install_requires
)
