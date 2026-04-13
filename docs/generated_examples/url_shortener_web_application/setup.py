from setuptools import find_packages, setup

setup(
    name="url_shortener",
    version="0.1.0",
    packages=find_packages(),
    include_package_data=True,
    install_requires=[
        "Flask==3.1.3",
        "requests==2.33.0",
        "pytest==9.0.3",
        "Flask-Session==0.4.0",
    ],
    entry_points={
        "console_scripts": [
            "url-shortener=app:app.run",
        ],
    },
)
