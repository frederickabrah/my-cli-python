from setuptools import setup
setup(
    name='my-cli-python',
    version='0.1.0',
    py_modules=['app'],
    install_requires=['typer'],
    entry_points={'console_scripts': ['my-cli-python=app:app']}
)