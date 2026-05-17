# fast-fps-metrics

A high-performance Python package for calculating FPS metrics from frame time data. Built with a C++ extension for fast calculations.

## Features

- **Fast Calculations**: Core metrics computed in optimized C++ code
- **Comprehensive Metrics**:
  - Average frame time (ms)
  - Average FPS
  - Maximum frame time (ms)
  - Minimum frame time (ms)
  - 1% Low FPS (99th percentile frame time)
  - Frame time variance
- **CLI Tool**: Analyze frame time data directly from the command line
- **Easy to Use**: Simple Python API

## Installation

### From PyPI

```bash
pip install fast-fps-metrics
```

### Anaconda Example

```bash
conda create -n test-fastfps python=3.14
conda activate test-fastfps
conda install -c oleandr fast-fps-metrics
python -m fast_fps_metrics.cli
```

### From Local Conda Build

```bash
conda install --use-local fast-fps-metrics
```

### From Source

```bash
git clone https://github.com/Oleandr/fast-fps-metrics.git
cd fast-fps-metrics
pip install -e .
```

## Usage

### Command Line

Run with the bundled sample data:

```bash
fast-fps-metrics
```

or

```bash
python -m fast_fps_metrics.cli
```

Analyze a custom frame time file:

```bash
fast-fps-metrics my_frametimes.txt
```

or

```bash
python -m fast_fps_metrics.cli my_frametimes.txt
```

Output:
```
Frame Count:              100
Average Frame Time (ms):  16.67
Average FPS:              60.00
Max Frame Time (ms):      33.33
Min Frame Time (ms):      10.00
1% Low FPS:               30.00
Frame Time Variance:      2.34
```

### Python API

```python
from fast_fps_metrics import calculate_metrics

# Frame times in milliseconds
frame_times = [16.67, 16.67, 16.67, 33.33, 16.67, ...]

metrics = calculate_metrics(frame_times)

print(f"Average FPS: {metrics['avg_fps']:.2f}")
print(f"1% Low FPS: {metrics['p1_fps']:.2f}")
print(f"Frame Time Variance: {metrics['frame_time_variance']:.2f}")
```

## Input File Format

The input file should contain frame times in milliseconds, one value per line. Comments (lines starting with `#`) are ignored.

Example `frametimes.txt`:
```
16.67
16.67
16.67
33.33
16.67
16.67
```

## Metrics Explained

- **Average Frame Time**: Mean of all frame times
- **Average FPS**: Calculated as 1000 / average_frame_time
- **Max/Min Frame Time**: Maximum and minimum frame times
- **1% Low FPS**: The FPS at the 99th percentile frame time (the slowest 1% of frames). This metric is useful for understanding performance during occasional stutters.
- **Frame Time Variance**: Measure of frame time consistency. Lower values indicate more consistent frame times.

## Building from Source

### Requirements

- Python 3.10+
- C++14 compatible compiler
- setuptools

### Build

```bash
pip install -e .
```

## Building with Conda

```bash
conda-build recipe
```

## Development

### Running Tests

```python
import fast_fps_metrics

# Test with sample data
frame_times = [16.67] * 100 + [33.33] * 10
metrics = fast_fps_metrics.calculate_metrics(frame_times)
print(metrics)
```

## Author

Andriy Boichuk
