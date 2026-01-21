# Quick Start Guide

## Installation

First, install Copier:

```bash
pip install copier
```

Or with pipx (recommended):

```bash
pipx install copier
```

## Basic Usage

### 1. Generate a new service

Navigate to where you want to create your new service and run:

```bash
copier copy /path/to/copier-zephyr-service-template ./my-new-service
```

You'll be prompted with questions like:

```
🎤 What is the name of your service?
   Battery

🎤 Brief description of your service
   Battery monitoring and management service

🎤 Include the blink example function?
   No

🎤 Author name (optional)
   John Doe

🎤 Copyright year
   2024
```

### 2. Generated Structure

After running the command, you'll get:

```
my-new-service/
├── CMakeLists.txt
├── Kconfig
├── module.yml
├── battery_service.c
├── battery_service.h
└── battery_service.proto
```

### 3. Integration

Copy the generated service to your Zephyr project's modules directory:

```bash
cp -r my-new-service /path/to/zephyr-project/modules/services/battery
```

Enable it in your `prj.conf`:

```
CONFIG_BATTERY_SERVICE=y
```

## Advanced Usage

### Non-interactive Mode

Create a service without prompts by providing all values upfront:

```bash
copier copy \
  --data service_name=Network \
  --data service_description="Network management service" \
  --data include_blink_example=false \
  --data author_name="Jane Smith" \
  --data year=2024 \
  /path/to/template ./network-service
```

### Update Existing Service

If you've generated a service and the template has been updated:

```bash
cd my-existing-service
copier update
```

This will apply template changes while preserving your customizations.

### Using with Git

If your template is in a git repository:

```bash
# From GitHub
copier copy gh:username/copier-zephyr-service-template ./my-service

# From GitLab
copier copy gl:username/copier-zephyr-service-template ./my-service

# From any git URL
copier copy https://github.com/username/repo.git ./my-service
```

## Example Services

### Example 1: Sensor Service

```bash
copier copy . ./sensor-service
```

Input:
- service_name: Sensor
- service_description: Provides sensor reading and data processing
- include_blink_example: No

Result: A sensor service with protobuf messages ready for sensor data handling.

### Example 2: LED Service

```bash
copier copy . ./led-service
```

Input:
- service_name: LED
- service_description: LED control and management
- include_blink_example: Yes

Result: An LED service with a working blink example to get started.

## File Overview

### Generated Files Explained

1. **Kconfig** - Configuration options for your service
   - Enables NANOPB, ZBUS, and logging
   - Allows users to enable/disable your service

2. **module.yml** - Zephyr module definition
   - Tells Zephyr this is a module
   - References CMake and Kconfig files

3. **CMakeLists.txt** - Build configuration
   - Adds protobuf files to build
   - Sets up include directories
   - Compiles source files

4. **{service}_service.h** - Public API
   - Channel declarations
   - Helper macros for message creation
   - Inline functions for easy API use

5. **{service}_service.c** - Implementation
   - Channel definitions
   - Message handlers
   - Async listener setup

6. **{service}_service.proto** - Message definitions
   - Defines Invoke messages (commands to service)
   - Defines Report messages (responses from service)

## Customizing Your Service

After generation, you can extend your service:

### Adding a New Function

1. Add to `.proto` file:
```protobuf
message Invoke {
    oneof sensor_invoke {
        Empty blink = 1;
        ReadRequest read_sensor = 2;  // New!
    }
}

message ReadRequest {
    uint32 sensor_id = 1;
}
```

2. Add to `.h` file:
```c
#define ALLOCA_MSG_SENSOR_SERVICE_INVOKE_READ(id) \
    &(struct msg_sensor_service_invoke) { \
        .which_sensor_invoke = MSG_SENSOR_SERVICE_INVOKE_READ_SENSOR_TAG, \
        .sensor_invoke.read_sensor = { .sensor_id = id } \
    }
```

3. Add handler in `.c` file:
```c
case MSG_SENSOR_SERVICE_INVOKE_READ_SENSOR_TAG:
    handle_read_sensor(&ivk->sensor_invoke.read_sensor);
    break;
```

## Troubleshooting

### Issue: Copier not found
**Solution**: Install with `pip install copier` or `pipx install copier`

### Issue: Template not generating files
**Solution**: Make sure you're in the template directory or use the full path

### Issue: Generated files have wrong names
**Solution**: Check that service_name doesn't contain spaces or special characters

## Next Steps

1. ✅ Generate your service
2. ✅ Integrate with Zephyr project
3. ✅ Customize the protobuf messages
4. ✅ Implement your business logic
5. ✅ Test with Zephyr

## Support

For issues or questions about:
- **Copier**: Check https://copier.readthedocs.io/
- **Zephyr**: Check https://docs.zephyrproject.org/
- **This template**: Open an issue in the repository

Happy coding! 🚀
