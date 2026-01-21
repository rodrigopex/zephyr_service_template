#!/usr/bin/env python3
"""
Example script showing how to use the Copier template programmatically
"""

from copier import run_copy

# Example 1: Interactive mode (will prompt for values)
# run_copy(".", "/tmp/my-new-service")

# Example 2: Non-interactive mode with predefined values
data = {
    "service_name": "Battery",
    "service_description": "Battery monitoring and management service",
    "include_blink_example": False,
    "author_name": "Your Name",
    "year": "2024"
}

run_copy(
    src_path=".",
    dst_path="/tmp/battery-service",
    data=data,
    unsafe=True  # Allow running without user confirmation
)

print("Service generated successfully at /tmp/battery-service")
