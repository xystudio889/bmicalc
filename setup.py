from setuptools import setup, find_packages

setup(
    name = 'bmi_healthy_calculator',
    version = '0.1.0',
    packages=find_packages(),
    install_requires = [],
    python_requires = '>=3',
    author = 'xystudio',
    author_email = '173288240@qq.com',
    description = 'Bmi计算器',
    long_description = open('README.md',encoding='utf-8').read(),
    long_description_content_type='text/markdown',
    license = 'MIT',
    url = 'https://github.com/xystudio889/bmicalc',
    entry_points={
        "console_scripts": [
            "bmicalc = bmicalc.__main__:main",
        ]
    },
    classifiers=[
        'Programming Language :: Python :: 3',
        'License :: OSI Approved :: MIT License',
        'Operating System :: OS Independent',
    ],
    keywords = ['bmi', 'calculator', 'health', 'calc'],
)
