# Port Status Monitoring Tool using SDN

## Objective
To monitor switch port status (up/down) and generate alerts using Software Defined Networking.

## Tools Used
- Mininet
- POX Controller

## Project Description
This project implements a port monitoring system using POX controller. It detects port status changes and generates alerts when a link goes up or down.

## Features
- Detect port up/down events
- Generate alert messages
- Simulate network using Mininet
- Demonstrate normal and failure scenarios

## How to Run

### Step 1: Start Controller
cd ~/pox
./pox.py forwarding.l2_learning port_monitor

### Step 2: Start Mininet
sudo mn --controller=remote

### Step 3: Test
pingall
link s1 h1 down

## Test Cases

### Normal Case
All hosts can communicate (0% packet loss)

### Failure Case
When link goes down, communication fails and alert is generated

## Output
Screenshots are available in the outputs/ folder.

## Conclusion
The system successfully detects port status changes and demonstrates SDN-based monitoring.
