"""
Setup script for fast-fps-metrics
"""

from setuptools import setup, Extension
import sys

ext_modules = [
    Extension(
        'fast_fps_metrics._metrics',
        sources=['src/metrics.cpp'],
        language='c++',
        extra_compile_args=[
            '/std:c++14' if sys.platform == 'win32' else '-std=c++14',
            '/O2' if sys.platform == 'win32' else '-O3',
        ],
    ),
]

setup(
    name='fast-fps-metrics',
    version='0.1.0',
    description='Fast FPS metrics calculation with C++ extension',
    long_description=open('README.md').read(),
    long_description_content_type='text/markdown',
    author='Andriy Boichuk',
    url='https://github.com/Oleandr/fast-fps-metrics',
    license='MIT',
    packages=['fast_fps_metrics'],
    include_package_data=True,
    package_data={
        'fast_fps_metrics': ['sample_frametimes.txt'],
    },
    ext_modules=ext_modules,
    entry_points={
        'console_scripts': [
            'fast-fps-metrics=fast_fps_metrics.cli:main',
        ],
    },
    classifiers=[
        'Development Status :: 3 - Alpha',
        'Intended Audience :: Developers',
        'License :: OSI Approved :: MIT License',
        'Programming Language :: Python :: 3',
        'Programming Language :: Python :: 3.10',
        'Programming Language :: Python :: 3.11',
        'Programming Language :: Python :: 3.12',
        'Programming Language :: Python :: 3.13',
    ],
    python_requires='>=3.10',
    zip_safe=False,
)
