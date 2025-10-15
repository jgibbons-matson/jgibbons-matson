# Palo Alto Panorama Device List Application

This Python application connects to a Palo Alto Panorama server and outputs a list of managed devices in a simple text format.

## Prerequisites

- Python 3.6 or higher
- Access to a Palo Alto Panorama server
- API key or username/password credentials

## Installation

1. Install the required dependencies:

```bash
pip install -r requirements.txt
```

## Configuration

### Option 1: Environment Variables (Recommended)

1. Copy the example environment file:
```bash
cp .env.example .env
```

2. Edit `.env` and add your Panorama credentials:
```bash
PANORAMA_HOST=your-panorama-hostname
PANORAMA_API_KEY=your-api-key
```

3. Load the environment variables (if using a `.env` file with a tool like `python-dotenv`, or manually export them):
```bash
export PANORAMA_HOST=your-panorama-hostname
export PANORAMA_API_KEY=your-api-key
```

### Option 2: Command-Line Arguments

You can also provide credentials directly via command-line arguments (see Usage below).

## Generating an API Key

To generate an API key from Panorama:

1. Log in to Panorama web interface
2. Navigate to your username in the top right
3. Select "Setup" 
4. Or use this command via SSH/CLI:
```
request api-key username <username> password <password>
```

## Usage

### Using Environment Variables:

```bash
python list_panorama_devices.py
```

### Using Command-Line Arguments with API Key:

```bash
python list_panorama_devices.py --hostname panorama.example.com --api-key YOUR_API_KEY
```

### Using Command-Line Arguments with Username/Password:

```bash
python list_panorama_devices.py --hostname panorama.example.com --username admin --password YOUR_PASSWORD
```

## Output Format

The script outputs a simple text list showing:
- Hostname
- Serial number
- IP address (if available)
- Model (if available)
- Software version (if available)

Example output:
```
Connecting to Panorama at panorama.example.com...
Managed Devices (5 total):
------------------------------------------------------------
Hostname: fw-01 | Serial: 001234567890 | IP: 10.0.0.1 | Model: PA-220 | Version: 10.1.0
Hostname: fw-02 | Serial: 001234567891 | IP: 10.0.0.2 | Model: PA-220 | Version: 10.1.0
Hostname: fw-03 | Serial: 001234567892 | IP: 10.0.0.3 | Model: PA-3020 | Version: 10.1.0
------------------------------------------------------------
```

## Security Notes

- **Never commit credentials to version control**
- The `.env` file is excluded from git (add it to `.gitignore`)
- API keys are preferred over username/password authentication
- Ensure your Panorama server uses HTTPS

## Troubleshooting

- **Connection refused**: Verify the hostname and ensure the Panorama server is reachable
- **Authentication failed**: Verify your API key or username/password credentials
- **SSL certificate errors**: The script uses SSL verification by default. For self-signed certificates, you may need to configure certificate verification in the panos library
- **No devices found**: Ensure your Panorama server has connected managed devices

## License

This script is provided as-is for use with Palo Alto Networks Panorama.
