# Watchdog

**Watchdog** is a Python-based parental monitoring tool designed to help parents oversee their children's computer usage and online activities.

It periodically captures screenshots of the monitored screen (every 10 seconds by default) and automatically uploads them to an AWS S3 bucket for secure storage and later review.

Watchdog runs as a background process and supports application-specific monitoring, allowing users to configure which applications should be monitored.

## Features

- **Periodic Screen Capture:** Automatically captures screenshots at configurable intervals.
- **AWS S3 Integration:** Uploads captured screenshots to an S3 bucket for storage and later review.
- **Background Execution:** Runs silently as a background process.
- **Application-Specific Monitoring:** Allows monitoring to be restricted to selected applications.
- **Configurable Settings:** Customize monitoring intervals and execution behavior.

## Project Goals

To provide parents with a lightweight, configurable tool for promoting safer and more responsible digital habits.

## Privacy & Security

Watchdog should only be deployed on devices you own or are authorized to monitor. Monitoring must be transparent and comply with applicable privacy laws. Access to captured screenshots and AWS storage should be properly secured.
