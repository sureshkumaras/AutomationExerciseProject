# config_reader.py
import configparser

config = configparser.ConfigParser()
config.read("config/config.ini")


def get_base_url(environment):
    print(config[environment]["base_url"])
    return config[environment]["base_url"]