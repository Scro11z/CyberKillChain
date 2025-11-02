import subprocess

print("This program must be ran with sudo ")
print("You need to have whois installed! ")
print("Amass must be installed ")
print("Nikto must be installed ")

'''nmap script'''

target = input("Whats the target ip? ")

ports = input("type in port numbers to scan for all use 0-65535 ")

choice = input("Stealth, Service, All? ")

save = input("Save? Y/n ")

if save == "Y" or save == "y":
    file_name = input("Filename? ")

if choice == "Stealth" and (save == "Y" or save == "y"):
        cmd = ["sudo", "nmap", "-sS","-T2", "--max-rate", "10", "-f","-D", "RND:10", "-oX", file_name, target, "-p", ports]
        out = subprocess.run(cmd, capture_output=True)
        print(out.stdout.decode("utf-8") + out.stderr.decode("utf-8"))

if choice == "Stealth" and (save == "N" or save == "n"):
        cmd = ["sudo", "nmap", "-sS","-T2", "--max-rate", "10", "-f","-D", "RND:10", target, "-p", ports]
        out = subprocess.run(cmd, capture_output=True)
        print(out.stdout.decode("utf-8") + out.stderr.decode("utf-8"))

elif choice == "Service" and (save == "Y" or save == "y") :
        cmd = ["sudo", "nmap", "-sV","-O", "-D", "RND:10", "-Pn", "-oX", file_name + ".txt", target, "-p", ports]
        out = subprocess.run(cmd, capture_output=True)
        print(out.stdout.decode("utf-8") + out.stderr.decode("utf-8"))

elif choice == "Service" and (save == "N" or save == "n") :
        cmd = ["sudo", "nmap", "-sV","-O", "-D", "RND:10", "-Pn", target, "-p", ports]
        out = subprocess.run(cmd, capture_output=True)
        print(out.stdout.decode("utf-8") + out.stderr.decode("utf-8"))

elif choice == "All" and (save == "Y" or save == "y") :
        cmd = ["sudo", "nmap", "-A", "-sV","-O", "-D", "RND:10", "-Pn", "-oN", file_name, target, "-p", ports]
        out = subprocess.run(cmd, capture_output=True)
        print(out.stdout.decode("utf-8") + out.stderr.decode("utf-8"))

elif choice == "All" and (save == "N" or save == "n") :
        cmd = ["sudo", "nmap", "-A", "-sV","-O", "-D", "RND:10", "-Pn", target, "-p", ports]
        out = subprocess.run(cmd, capture_output=True)
        print(out.stdout.decode("utf-8") + out.stderr.decode("utf-8"))

'''Whois script'''

whois = input("Run Whois? Y/n " )
if whois == "Y" or whois == "y":
    cmd = ["whois", target]
    out = subprocess.run(cmd, capture_output=True)
    print(out.stdout.decode("utf-8") + out.stderr.decode("utf-8"))
elif whois == "N" or whois == "n":
    exit()

'''Amass Script'''

amass = input("Run Amass? y/n ")

if amass == "N" or amass == "n":
    exit()

AorP = input("active or passive? a/p ")

save_file = input("Should i save the result? (y/n) ")

if save_file == "Y" or save_file == "y":
    name = input("What is the name of the result? ")

if save_file == "Y" or save_file == "y" and AorP == "a":
    cmd = ["amass", "enum", "-active", "-d", target, "-src", "-ip","-o", name]
    out = subprocess.run(cmd, capture_output=True)
    print(out.stdout.decode("utf-8") + out.stderr.decode("utf-8"))

elif save_file == "N" or save_file == "n"and AorP == "a" :
    cmd = ["amass", "enum", "-active", "-d", target, "-src"]
    out = subprocess.run(cmd, capture_output=True)
    print(out.stdout.decode("utf-8") + out.stderr.decode("utf-8"))

elif save_file == "Y" or save_file == "y" and AorP == "p":
    cmd = ["amass", "enum", "-passive", "-d", target, "-src","-o", name]
    out = subprocess.run(cmd, capture_output=True)
    print(out.stdout.decode("utf-8") + out.stderr.decode("utf-8"))

elif save_file == "N" or save_file == "n" and AorP == "p":
    cmd = ["amass", "enum", "-passive", "-d", target, "-src"]
    out = subprocess.run(cmd, capture_output=True)
    print(out.stdout.decode("utf-8") + out.stderr.decode("utf-8"))


'''Nikto '''

nikto = input("Run nikto? y/n: ")

save = input("Save results? y/n: ")

if save == "y" or save == "Y":
    name = input("Filename? ")
    format = input("Format? ")

if nikto == "y":
    option = input("All?, or Regular a/r ")

    if nikto == 'n':
        exit()

if nikto == "Y" or "y" and option == "a" and (save == "Y" or save == "y"):
        cmd = ["sudo", "nikto", "-h", target, "-o", name, "-Format", format, "-Plugins", "all", "-C", "all"]
        out = subprocess.run(cmd, capture_output=True)
        print(out.stdout.decode("utf-8") + out.stderr.decode("utf-8"))

if nikto == "Y" or "y" and option == "r" and (save == "Y" or save == "y"):
        cmd = ["sudo", "nikto", "-h", target, "-o", name, "-Format", format]
        out = subprocess.run(cmd, capture_output=True)
        print(out.stdout.decode("utf-8") + out.stderr.decode("utf-8"))

if nikto == "Y" or "y" and option == "a" and (save == "N" or save == "n"):
        cmd = ["sudo", "nikto", "-h", target, "-Plugins", "all", "-C", "all"]
        out = subprocess.run(cmd, capture_output=True)
        print(out.stdout.decode("utf-8") + out.stderr.decode("utf-8"))

if nikto == "Y" or "y" and option == "r" and (save == "N" or save == "n"):
        cmd = ["sudo", "nikto", "-h", target]
        out = subprocess.run(cmd, capture_output=True)
        print(out.stdout.decode("utf-8") + out.stderr.decode("utf-8"))
