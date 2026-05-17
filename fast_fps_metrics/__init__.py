"""
fast-fps-metrics: Fast FPS metrics calculation
"""

__version__ = "0.1.0"

from . import _metrics


def calculate_metrics(frame_times):
    """
    Calculate FPS metrics from a list of frame times in milliseconds.
    
    Args:
        frame_times: List of frame times in milliseconds
        
    Returns:
        Dictionary with metrics:
        - avg_frame_time: Average frame time in ms
        - avg_fps: Average FPS
        - max_frame_time: Maximum frame time in ms
        - min_frame_time: Minimum frame time in ms
        - p1_fps: 1% low FPS (FPS at 99th percentile frame time)
        - frame_time_variance: Variance of frame times
    """
    return _metrics.calculate_metrics(frame_times)
