# Copier Zephyr Service Template - Summary

## What This Template Does

This Copier template generates a complete Zephyr RTOS service module based on your UI service example. It creates all necessary files with proper naming conventions and configurations.

## Template Structure

```
copier-zephyr-service-template/
├── copier.yml                                           # Main configuration
├── README.md                                            # Full documentation
├── QUICKSTART.md                                        # Quick start guide
├── .gitignore                                           # Git ignore rules
├── example_usage.py                                     # Python usage example
├── test_template.py                                     # Validation script
└── template/                                            # Template files
    ├── .copier-answers.yml.jinja                       # Tracks user answers
    ├── Kconfig.jinja                                   # Zephyr config template
    ├── module.yml.jinja                                # Module definition template
    ├── CMakeLists.txt.jinja                            # CMake build template
    ├── {{ service_name_lower }}_service.h.jinja        # Header file template
    ├── {{ service_name_lower }}_service.c.jinja        # Source file template
    └── {{ service_name_lower }}_service.proto.jinja    # Protobuf template
```

## Key Features

### 1. **Dynamic Naming**
- Automatically converts service names to proper case formats:
  - Input: "Battery" → Generates: battery_service.c, BATTERY_SERVICE in Kconfig
  - Input: "Sensor" → Generates: sensor_service.c, SENSOR_SERVICE in Kconfig

### 2. **Smart Templates**
All files use Jinja2 templating:
- Variables like `{{ service_name }}`, `{{ service_name_lower }}`, `{{ service_name_upper }}`
- Conditional blocks for optional features (e.g., blink example)
- Automatic date/year insertion

### 3. **Complete Zephyr Integration**
- Kconfig with proper dependencies (NANOPB, ZBUS)
- CMakeLists.txt with protobuf handling
- Module.yml for Zephyr module system
- Logging support with configurable levels

### 4. **Protocol Buffers Support**
- Nanopb integration
- Invoke/Report message patterns
- Anonymous oneofs for efficient messaging

### 5. **Zbus Messaging**
- Two channels: invoke (commands) and report (responses)
- Async listener pattern
- Proper channel definitions with observers

## How to Use

### Quick Start

```bash
# Install Copier
pip install copier

# Generate a new service
copier copy copier-zephyr-service-template ./my-service

# Answer the prompts
# - Service name: Battery
# - Description: Battery monitoring service
# - Include blink: No
# - Author: Your Name
# - Year: 2024
```

### Result

You'll get a complete service module:

```
my-service/
├── CMakeLists.txt          # Build configuration
├── Kconfig                 # Configuration options
├── module.yml              # Zephyr module definition
├── battery_service.c       # Implementation
├── battery_service.h       # Public API
└── battery_service.proto   # Message definitions
```

## Configuration Options

The template asks for:

1. **service_name**: Your service name (e.g., "Battery", "LED", "Network")
   - Auto-generates lowercase and uppercase versions
   - Used in all file names and code

2. **service_description**: Brief description
   - Appears in Kconfig help text
   - Documents the service purpose

3. **include_blink_example**: Boolean
   - If true: includes example blink function
   - If false: generates clean service skeleton

4. **author_name**: Optional author name
   - For future copyright/license additions

5. **year**: Copyright year
   - Defaults to current year

## Generated Code Patterns

### Kconfig Pattern
```kconfig
config BATTERY_SERVICE
    bool "Battery Service Module"
    select NANOPB
    select ZBUS
    select ZBUS_ASYNC_LISTENER
    help
      Enable this option to include the Battery Service Module in the build.
      Battery monitoring service.
```

### Protobuf Pattern
```protobuf
message MsgBatteryService {
    message Empty {}
    
    message Invoke {
        oneof battery_invoke {
            Empty read_level = 1;
        }
    }
    
    message Report {
        oneof battery_report {
            Empty error_code = 1;
        }
    }
}
```

### C Code Pattern
```c
ZBUS_CHAN_DEFINE(chan_battery_service_invoke, 
                 struct msg_battery_service_invoke, 
                 NULL, NULL,
                 ZBUS_OBSERVERS(alis_battery_service), 
                 MSG_BATTERY_SERVICE_INVOKE_INIT_DEFAULT);

void api_handler(const struct zbus_channel *chan, const void *msg)
{
    const struct msg_battery_service_invoke *ivk = msg;
    
    switch (ivk->which_battery_invoke) {
    case MSG_BATTERY_SERVICE_INVOKE_READ_LEVEL_TAG:
        read_battery_level();
        break;
    }
}

ZBUS_ASYNC_LISTENER_DEFINE(alis_battery_service, api_handler);
```

## Extending Generated Services

After generation, you can easily add new functionality:

### 1. Add New Messages
Edit the `.proto` file to add new invoke/report messages

### 2. Add Handlers
Add new case statements in the api_handler switch

### 3. Add Helper Functions
Use the macro pattern in `.h` for easy API access

### 4. Add Configuration
Extend Kconfig with service-specific options

## Integration with Zephyr Projects

### Step 1: Generate Service
```bash
copier copy template-path ./modules/services/my-service
```

### Step 2: Enable in Project
Add to `prj.conf`:
```
CONFIG_MY_SERVICE=y
CONFIG_MY_SERVICE_LOG_LEVEL_DBG=y
```

### Step 3: Use in Code
```c
#include "my_service.h"

// Publish command
my_service_blink(K_FOREVER);
```

## Advanced Features

### Template Validation
Run the test script to validate template generation:
```bash
python test_template.py
```

### Programmatic Usage
Use the Python API for automation:
```python
from copier import run_copy

run_copy("template-path", "output-path", data={
    "service_name": "Network",
    "service_description": "Network management",
    "include_blink_example": False
})
```

### Update Existing Services
```bash
cd my-existing-service
copier update
```

## Best Practices

1. **Service Naming**: Use PascalCase (Battery, LED, Network)
2. **Keep it Simple**: Start with basic functionality, extend later
3. **Document Messages**: Add comments in .proto files
4. **Error Handling**: Use Report messages for error feedback
5. **Logging**: Use appropriate log levels (DBG, INF, WRN, ERR)

## Troubleshooting

### Common Issues

**Issue**: Generated files have wrong extensions
- **Cause**: Template files must end in `.jinja`
- **Fix**: Ensure all template files are named correctly

**Issue**: Variables not substituted
- **Cause**: Incorrect Jinja2 syntax
- **Fix**: Check `{{ variable }}` syntax, ensure proper escaping

**Issue**: Service won't compile
- **Cause**: Missing dependencies in Kconfig
- **Fix**: Ensure NANOPB and ZBUS are selected

## Files Included

### Documentation
- `README.md` - Complete documentation
- `QUICKSTART.md` - Quick start guide
- `SUMMARY.md` - This file

### Configuration
- `copier.yml` - Template configuration with questions

### Template Files
- `Kconfig.jinja` - Zephyr configuration
- `module.yml.jinja` - Module definition
- `CMakeLists.txt.jinja` - Build system
- `*_service.h.jinja` - Header template
- `*_service.c.jinja` - Source template
- `*_service.proto.jinja` - Protobuf template

### Utilities
- `example_usage.py` - Python usage examples
- `test_template.py` - Validation script
- `.gitignore` - Git ignore patterns

## Next Steps

1. ✅ Review the README.md for detailed documentation
2. ✅ Check QUICKSTART.md for quick examples
3. ✅ Run example_usage.py to see Python API
4. ✅ Generate your first service
5. ✅ Customize and extend as needed

## Support and Resources

- **Copier Documentation**: https://copier.readthedocs.io/
- **Zephyr RTOS**: https://docs.zephyrproject.org/
- **Nanopb**: https://jpa.kapsi.fi/nanopb/
- **Zbus**: https://docs.zephyrproject.org/latest/services/zbus/

---

Created from your UI service example files. Ready to generate infinite Zephyr services! 🚀
