# SSH Log Analyzer

A Python tool that scans Linux SSH login logs and finds which IP addresses are trying to break in.

I'm a cybersecurity and information assurance student, and I'm building this project step by step to learn Python and log analysis.

<img width="842" height="514" alt="screenshot" src="https://github.com/user-attachments/assets/73f559ad-7dbf-4ae1-9cc1-80427e979009" />
## What it does

- Reads a Linux SSH log file (`auth.log`) line by line
- Finds every failed login attempt
- Pulls the attacker's IP address out of each failed attempt
- Builds a scoreboard showing how many times each IP failed

### Example output

```
Failed logins: 221
203.0.113.45 150
192.168.1.20 3
198.51.100.7 28
192.0.2.99 40
```

`203.0.113.45` failed 150 times, which looks like a brute-force attack. `192.168.1.20` only failed 3 times, which looks like a normal user mistyping a password.

## How to run it

1. Install [Python 3](https://www.python.org/downloads/)
2. Put `log_analyzer.py` and `sample_auth.log` in the same folder
3. Open a terminal in that folder and run:

```
python log_analyzer.py
```

## Sample data

`sample_auth.log` is a fake log made for testing. The attacker IPs come from address ranges reserved for documentation and examples (`203.0.113.x`, `198.51.100.x`, `192.0.2.x`), so they don't belong to real people.

## What I learned

- Reading files in Python with `open()` and a `for` loop
- Searching text with `in`
- Splitting a line into words with `.split()` and finding a word's position with `.index()`
- Counting things with a dictionary
- Reading Python error messages (`FileNotFoundError`, `IndentationError`, `AttributeError`) and fixing them

## Coming soon

- [ ] Use timestamps to detect brute-force attacks (many failures in a few minutes)
- [ ] Detect password spraying (one IP trying many different usernames)
- [ ] Alert when an IP that failed many times finally logs in successfully
- [ ] Generate an HTML report with a chart
