import setuptools

requires = [
    'backoff==2.2.1',
    'flatten-dict==0.6.0',
    'requests==2.34.2',
]

tests_require = [
    'flake8==7.5.0',
    'flake8-import-order==0.19.2',
    'flake8-print==5.0.0',
    'flake8-quotes==3.4.0',
    'pytest==9.2.0',
    'pytest-cov==7.1.0',
    'pytest-mock==3.17.0',
    'pytest-responses==0.6.0',
    'responses==0.26.3',
]

extras_require = {
    'test': tests_require,
    'dev': requires + tests_require
}

setuptools.setup(
    name='arkecosystem-client',
    description='A simple Python API client for the ARK Blockchain.',
    version='2.0.0',
    author='Ark Ecosystem',
    author_email='info@client.io',
    url='https://github.com/ArkEcosystem/python-client',
    packages=setuptools.find_packages(exclude=['tests', 'tests.*']),
    python_requires='>=3.11',
    install_requires=requires,
    extras_require=extras_require,
)
