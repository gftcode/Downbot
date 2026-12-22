from config.loader import load_config
from validation.url import validate_url

config = load_config()
print(config)

is_online: bool = validate_url("https://google.com") # example
print(is_online)
