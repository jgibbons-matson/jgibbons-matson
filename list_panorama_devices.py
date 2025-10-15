#!/usr/bin/env python3
"""
Palo Alto Panorama - List Managed Devices

This script connects to a Palo Alto Panorama server and outputs a list of
all managed devices in a simple text format.
"""

import os
import sys
import argparse
from panos.panorama import Panorama


def get_managed_devices(hostname, api_key=None, username=None, password=None):
    """
    Connect to Panorama and retrieve list of managed devices.
    
    Args:
        hostname: Panorama hostname or IP address
        api_key: API key for authentication (preferred)
        username: Username for authentication (if API key not provided)
        password: Password for authentication (if API key not provided)
    
    Returns:
        List of managed device objects
    """
    try:
        # Connect to Panorama
        if api_key:
            pano = Panorama(hostname, api_key=api_key)
        elif username and password:
            pano = Panorama(hostname, api_username=username, api_password=password)
        else:
            raise ValueError("Must provide either API key or username/password")
        
        # Refresh device list from Panorama
        devices = pano.refresh_devices(expand_vsys=False)
        
        return devices
    
    except Exception as e:
        print(f"Error connecting to Panorama: {e}", file=sys.stderr)
        sys.exit(1)


def print_device_list(devices):
    """
    Print devices in a simple text list format.
    
    Args:
        devices: List of device objects from Panorama
    """
    if not devices:
        print("No managed devices found.")
        return
    
    print(f"Managed Devices ({len(devices)} total):")
    print("-" * 60)
    
    for device in devices:
        # Get basic device information
        serial = getattr(device, 'serial', 'N/A')
        hostname = getattr(device, 'hostname', 'N/A')
        
        # Try to get additional info if available
        try:
            device_info = []
            device_info.append(f"Hostname: {hostname}")
            device_info.append(f"Serial: {serial}")
            
            # Additional attributes that may be available
            if hasattr(device, 'ip_address') and device.ip_address:
                device_info.append(f"IP: {device.ip_address}")
            if hasattr(device, 'model') and device.model:
                device_info.append(f"Model: {device.model}")
            if hasattr(device, 'sw_version') and device.sw_version:
                device_info.append(f"Version: {device.sw_version}")
            
            print(" | ".join(device_info))
        except Exception as e:
            # Fallback to simple output if detailed info unavailable
            print(f"Hostname: {hostname} | Serial: {serial}")
    
    print("-" * 60)


def main():
    """Main function to handle command-line arguments and execute script."""
    parser = argparse.ArgumentParser(
        description='List managed devices from Palo Alto Panorama'
    )
    
    parser.add_argument(
        '--hostname',
        help='Panorama hostname or IP address',
        default=os.environ.get('PANORAMA_HOST')
    )
    parser.add_argument(
        '--api-key',
        help='API key for authentication',
        default=os.environ.get('PANORAMA_API_KEY')
    )
    parser.add_argument(
        '--username',
        help='Username for authentication',
        default=os.environ.get('PANORAMA_USERNAME')
    )
    parser.add_argument(
        '--password',
        help='Password for authentication',
        default=os.environ.get('PANORAMA_PASSWORD')
    )
    
    args = parser.parse_args()
    
    # Validate required arguments
    if not args.hostname:
        print("Error: Panorama hostname is required. Provide via --hostname or PANORAMA_HOST environment variable.",
              file=sys.stderr)
        sys.exit(1)
    
    if not args.api_key and not (args.username and args.password):
        print("Error: Authentication required. Provide either --api-key or --username and --password.",
              file=sys.stderr)
        sys.exit(1)
    
    # Get managed devices
    print(f"Connecting to Panorama at {args.hostname}...")
    devices = get_managed_devices(
        args.hostname,
        api_key=args.api_key,
        username=args.username,
        password=args.password
    )
    
    # Print device list
    print_device_list(devices)


if __name__ == '__main__':
    main()
