"""Serves as the point of entry to the Expense Tracker Application.

Date: 8 December 2026 (Yes, a little late I started over from scratch.)
Project: Expense Tracker (Project 3)
Student: Jimmy Morrison
Class: IT-566: Computer Scripting Techniques (Great Class!)
"""

from argparse import ArgumentParser

import yaml


def main():
    """Execute main program."""
    args = configure_and_parse_commandline_arguments()
    config = read_config_file(args.configfile)
    # Sprint 1 check: show that the YAML file was read.
    print(f"App name: {config['meta']['app_name']}")
    print(f"Data directory: {config['files']['data_dir']}")
    print(f"Database settings: {config['database']['connection']}")


def read_config_file(config_filename: str) -> dict:
    """Read the YAML configuration file and return it as a dictionary."""
    # safe_load only builds plain Python types (dict, list, str, int)
    # from the file, so a config file cannot run code.
    with open(config_filename, 'r') as f:
        config = yaml.safe_load(f)
    return config


def configure_and_parse_commandline_arguments():
    """Configure and parse command-line arguments."""
    parser = ArgumentParser(
        prog='main.py',
        description='Start the Expense Tracker with a configuration file.',
        epilog='IT-566 Project 3 | Jimmy Morrison')

    parser.add_argument('-c', '--configfile',
                        help='Configuration file to load.',
                        required=True)
    args = parser.parse_args()
    return args


if __name__ == '__main__':
    main()
    