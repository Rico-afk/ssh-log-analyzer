#Log Analyzer 
print("Program started!")

count = 0

with open(r"C:\Users\ricoi\OneDrive\Desktop\sample_auth.log\sample_auth.log") as f:    
    for line in f:
        if "Failed password" in line:
            parts = line.split()

            i = parts.index("from")

            ip = parts[i + 1]
            print(ip)

            count = count + 1

            print("Failed logins:", count)