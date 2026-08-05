import socket
Services = {
    21:"FTP",
    22:"SSH",
    23:"Telnet",
    80:"HTTP",
    443:"HTTPS",
    3306:"MySQL",
    8080:"HTTP-Alt",
    8443:"HTTPS-Alt"
}
def scanPort(ip,port):
    try:
        sock = socket.socket(socket.AF_INET,socket.SOCK_STREAM)
        sock.timeout(1)
        result = sock.connect_ex((ip,port))
        sock.close()

        if result == 0:
            service = Services.get(port,"Unknown")
            print(f"[OPEN] Port {Port} -- {service}")
    except:
        pass
def main():
    ip = input("Enter ip to scan")
    start = int(input("Start port : "))
    end = int(input("End port : "))
    print(f"\nScanning {ip}...\n ")
    for port in range(start,end+1):
        scanPort(ip,port)
    print("\n Scan Complete.")
main()