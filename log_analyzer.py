#Log Analyzer
print("Program started!")

count = 0
counts = {}

with open("sample_auth.log") as f:
    for line in f:
        if "Failed password" in line:
            parts = line.split()
            i = parts.index("from")
            ip = parts[i + 1]

            if ip in counts:
                counts[ip] = counts[ip] + 1
            else:
                counts[ip] = 1

            count = count + 1

print("Failed logins:", count)

for ip, total in counts.items():
    print(ip, total)
