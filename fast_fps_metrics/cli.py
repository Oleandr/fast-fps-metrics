#!/usr/bin/env python
"""
Command-line interface for fast-fps-metrics
"""

import sys
import argparse
from pathlib import Path
from importlib.resources import files

from fast_fps_metrics import calculate_metrics


def main():
    """Main entry point for the CLI"""
    default_file = "sample_frametimes.txt"
    parser = argparse.ArgumentParser(
        description="Calculate FPS metrics from frame time data"
    )
    parser.add_argument(
        "file",
        type=str,
        nargs="?",
        default=default_file,
        help="Path to text file with frame times in milliseconds (one per line). Defaults to the packaged sample file."
    )
    
    args = parser.parse_args()
    
    # Read frame times from file or bundled sample file
    frame_times = []
    try:
        if args.file == default_file:
            sample_path = files("fast_fps_metrics").joinpath(default_file)
            with sample_path.open("r") as f:
                source = f
                for line in source:
                    line = line.strip()
                    if line and not line.startswith('#'):
                        try:
                            frame_times.append(float(line))
                        except ValueError:
                            print(f"Error: Invalid frame time value: {line}", file=sys.stderr)
                            sys.exit(1)
        else:
            file_path = Path(args.file)
            if not file_path.exists():
                print(f"Error: File '{args.file}' not found", file=sys.stderr)
                sys.exit(1)
            with open(file_path, 'r') as f:
                for line in f:
                    line = line.strip()
                    if line and not line.startswith('#'):
                        try:
                            frame_times.append(float(line))
                        except ValueError:
                            print(f"Error: Invalid frame time value: {line}", file=sys.stderr)
                            sys.exit(1)
        
        if not frame_times:
            print("Error: No frame times found in file", file=sys.stderr)
            sys.exit(1)
        
        # Calculate metrics
        metrics = calculate_metrics(frame_times)
        
        # Display results
        print(f"Frame Count:              {len(frame_times)}")
        print(f"Average Frame Time (ms):  {metrics['avg_frame_time']:.2f}")
        print(f"Average FPS:              {metrics['avg_fps']:.2f}")
        print(f"Max Frame Time (ms):      {metrics['max_frame_time']:.2f}")
        print(f"Min Frame Time (ms):      {metrics['min_frame_time']:.2f}")
        print(f"1% Low FPS:               {metrics['p1_fps']:.2f}")
        print(f"Frame Time Variance:      {metrics['frame_time_variance']:.2f}")
        
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
