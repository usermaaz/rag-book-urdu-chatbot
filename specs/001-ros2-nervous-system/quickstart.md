# Quickstart

This document provides instructions on how to build the Docusaurus book and run the examples for the "Robotic Nervous System (ROS 2)" module.

## Prerequisites

-   Node.js and Yarn installed.
-   A working ROS 2 Humble installation.
-   Python 3.9+ installed.

## Building the Book

1.  Navigate to the `book` directory.
2.  Install the dependencies: `yarn install`
3.  Start the development server: `yarn start`
4.  Open your browser to `http://localhost:3000` to view the book.

## Running the Examples

The code examples are located in the `book/static/code` directory. Each chapter has its own subdirectory with the corresponding examples.

To run a Python example:

1.  Make sure you have sourced your ROS 2 installation.
2.  Navigate to the directory containing the example.
3.  Run the Python script: `python3 <script_name>.py`

To view a URDF model:

1.  Make sure you have sourced your ROS 2 installation.
2.  Use the `urdf_tutorial` package to display the model: `ros2 launch urdf_tutorial display.launch.py model:=<path_to_urdf_file>`
