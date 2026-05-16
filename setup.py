#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
LogMind-CLI Setup
"""

from setuptools import setup, find_packages
import os

here = os.path.abspath(os.path.dirname(__file__))

with open(os.path.join(here, 'README.md'), encoding='utf-8') as f:
    long_description = f.read()

setup(
    name='logmind-cli',
    version='1.0.0',
    description='🧠 LogMind-CLI - Lightweight Intelligent Log Analysis & Anomaly Detection Engine',
    long_description=long_description,
    long_description_content_type='text/markdown',
    author='gitstq',
    author_email='',
    url='https://github.com/gitstq/LogMind-CLI',
    py_modules=['logmind'],
    python_requires='>=3.7',
    entry_points={
        'console_scripts': [
            'logmind=logmind:main',
        ],
    },
    classifiers=[
        'Development Status :: 5 - Production/Stable',
        'Intended Audience :: Developers',
        'Intended Audience :: System Administrators',
        'Topic :: System :: Logging',
        'Topic :: System :: Monitoring',
        'Topic :: Utilities',
        'License :: OSI Approved :: MIT License',
        'Programming Language :: Python :: 3',
        'Programming Language :: Python :: 3.7',
        'Programming Language :: Python :: 3.8',
        'Programming Language :: Python :: 3.9',
        'Programming Language :: Python :: 3.10',
        'Programming Language :: Python :: 3.11',
        'Programming Language :: Python :: 3.12',
        'Operating System :: OS Independent',
    ],
    keywords='log analysis cli monitoring anomaly detection devops sysadmin',
    project_urls={
        'Bug Reports': 'https://github.com/gitstq/LogMind-CLI/issues',
        'Source': 'https://github.com/gitstq/LogMind-CLI',
    },
)
