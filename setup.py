from setuptools import setup, find_packages

setup(
    name="demo-flask",
    packages=find_packages('src'),
    package_dir={'': 'src'},
    setup_requires=["pytest-runner"],
    tests_require=["pytest","pytest_env","flask","flask_sqlalchemy"]
)