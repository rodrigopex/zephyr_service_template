# Zephyr Service Module Template

This is a Copier template for generating Zephyr RTOS service modules with Protocol Buffers and Zbus support.

## Features

- Generates a complete Zephyr service module structure
- Protocol Buffers support with nanopb
- Zbus channels for message passing
- Configurable service name and description
- Optional example blink function
- Proper Kconfig integration
- CMake build configuration

## Prerequisites

- Python 3.7+
- Copier: `pip install copier`

## Usage

### Generate a new service from this template

```bash
copier copy path/to/this/template path/to/destination
```

Or if the template is in a git repository:

```bash
copier copy gh:your-username/copier-zephyr-service-template path/to/destination
```

### Interactive prompts

When you run the copier command, you'll be asked:

1. **service_name**: The name of your service (e.g., "Battery", "Sensor", "Network")
2. **service_description**: A brief description of what your service does
3. **include_blink_example**: Whether to include the example blink function
4. **author_name**: Optional author name for the files
5. **year**: Copyright year (defaults to current year)

### Example

```bash
$ copier copy . ../my-sensor-service

🎤 What is the name of your service? (e.g., UI, Battery, Sensor)
   Sensor
🎤 Brief description of your service
   Provides sensor reading and management functionalities
🎤 Include the blink example function?
   No
🎤 Author name (optional)
   John Doe
🎤 Copyright year
   2024
```

This will generate:

```
my-sensor-service/
├── CMakeLists.txt
├── Kconfig
├── module.yml
├── sensor_service.c
├── sensor_service.h
└── sensor_service.proto
```

## Generated Files

- **Kconfig**: Kconfig configuration for the service module
- **module.yml**: Zephyr module definition
- **CMakeLists.txt**: CMake build configuration
- **{service}_service.h**: Public API header file
- **{service}_service.c**: Implementation file with Zbus listeners
- **{service}_service.proto**: Protocol Buffers message definitions

## Integration with Zephyr Project

After generating your service:

1. Place the generated files in your Zephyr modules directory
2. Add the module to your `west.yml` or place it in the appropriate location
3. Enable the service in your project's `prj.conf`:
   ```
   CONFIG_{SERVICE_NAME}_SERVICE=y
   ```

## Customization

After generating the service, you can:

- Add more functions to the `.c` file
- Extend the protobuf messages in the `.proto` file
- Add more Zbus channels as needed
- Modify the Kconfig options
- Add additional CMake configuration

## Template Structure

```
copier-zephyr-service-template/
├── copier.yml                          # Template configuration
├── README.md                           # This file
└── template/                           # Template files
    ├── CMakeLists.txt.jinja
    ├── Kconfig.jinja
    ├── module.yml.jinja
    ├── {{ service_name_lower }}_service.c.jinja
    ├── {{ service_name_lower }}_service.h.jinja
    └── {{ service_name_lower }}_service.proto.jinja
```

## License

This template is provided as-is for creating Zephyr RTOS service modules.

## Contributing

Feel free to submit issues and enhancement requests!
