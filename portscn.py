import socket
import subprocess
import psutil
from colorama import init, Fore

# Color thangs
init()
GREEN = Fore.GREEN
RESET = Fore.RESET
RED = Fore.RED
def get_process_for_port(port):
    """
    Get the process name and PID listening on any port
    """
    for conn in psutil.net_connections(kind='inet'):
        # Chec if the connection is bound to the local address at the port
        if conn.laddr.port == port:
            try:
                # Get the service running at the port
                proc = psutil.Process(conn.pid)
                return proc.pid, proc.name()
            except psutil.NoSuchProcess:
                continue
    return None, None

def is_host_up(host):
    """
    Pinging the host to check if reachable
    """
    try:
        # Using Ping
        subprocess.run(["ping", "-c", "1", host], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        return True
    except subprocess.CalledProcessError:
        return False


def is_port_open(host, port):
    """
    Determine if 'Host' has an open 'Port'
    """

    # Create A Socket
    s = socket.socket()
    try:
        # Try connecting to host via port
        s.connect((host, port))
        # make timeout if you want more speed (less accuracy)
        #s.settimeout(0.2)
    except:
        # If no connect, closed port
        # return false
        return False
    else:
        #Connection established, open port
        return True


host = input("Enter the host: ")
# Iterate over ports 1 - 1024
if not is_host_up(host):
    print(f"{RED}[-] Host {host} is unreachable. Exiting...{RESET}")
else:
    print(f"{GREEN}[+] Host {host} is up. Scanning Ports...{RESET}")
    # Iterate ports 1 - 1024
    for port in range(1, 1025):
        if is_port_open(host, port):
            pid, process = get_process_for_port(port)
            if pid:
                print(f"{GREEN}[+] {host}:{port} is open. Process: {process} (PID: {pid}){RESET}")
            else:
                print(f"{RED}[-] {host}:{port} is open. No process info available.{RESET}")
        else:
            print(f"{RED}[-] {host}:{port} is closed        {RESET}", end="\r")




