import json

def show_values(*args):
    print(type(args))
    print(args)
show_values(10, 20, 30)

def show_options(**kwargs):
    print(type(kwargs))
    print(kwargs)
show_options(debug=True, timeout=30)

def build_config_duplicated(**kwargs):
    return {
        "host": "localhost" if "host" not in kwargs or kwargs["host"] is None else kwargs["host"], 
        "port": 8080 if "port" not in kwargs or kwargs["port"] is None else kwargs["port"],
        "debug": False if "debug" not in kwargs or kwargs["debug"] is None else kwargs["debug"],
        "timeout": 30 if "timeout" not in kwargs or kwargs["timeout"] is None else kwargs["timeout"]
    }
# print(json.dumps(build_config_duplicated(), indent=4, default=str))
# print(json.dumps(build_config_duplicated(host="production", port=443), indent=4, default=str))
# print(json.dumps(build_config_duplicated(port=None, username="admin", debug=True), indent=4, default=str))
# print(json.dumps(build_config_duplicated(debug=False, timeout=0), indent=4, default=str))

def build_config(**kwargs):
    config = {
        "host": "localhost",
        "port": 8080,
        "debug": False,
        "timeout": 30        
    }

    for key, value in kwargs.items():
        if key in config and value is not None:
            config[key] = value

    return config

print(json.dumps(build_config(), indent=4, default=str))
print(json.dumps(build_config(host="production", port=443), indent=4, default=str))
print(json.dumps(build_config(port=None, username="admin", debug=True), indent=4, default=str))
print(json.dumps(build_config(debug=False, timeout=0), indent=4, default=str))
