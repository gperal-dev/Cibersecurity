#!/usr/bin/env python3
"""
Advanced Port Scanner with Service Detection
Educational cybersecurity tool for penetration testing
Author: GPeral Developer
Version: 1.0
"""

import socket
import threading
import argparse
import sys
from datetime import datetime
import subprocess
import platform

class PortScanner:
    def __init__(self, target, threads=100):
        self.target = target
        self.threads = threads
        self.open_ports = []
        self.lock = threading.Lock()
        
        # Common service signatures
        self.services = {
            21: "FTP",
            22: "SSH",
            23: "Telnet", 
            25: "SMTP",
            53: "DNS",
            80: "HTTP",
            110: "POP3",
            135: "RPC",
            139: "NetBIOS",
            143: "IMAP",
            443: "HTTPS",
            993: "IMAPS",
            995: "POP3S",
            1433: "MSSQL",
            3306: "MySQL",
            3389: "RDP",
            5432: "PostgreSQL",
            5900: "VNC",
            8080: "HTTP-Proxy"
        }

    def scan_port(self, port):
        """Scan a single port"""
        try:
            # Create socket
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(1)
            
            # Attempt connection
            result = sock.connect_ex((self.target, port))
            
            if result == 0:
                service = self.services.get(port, "Unknown")
                banner = self.grab_banner(sock, port)
                
                with self.lock:
                    self.open_ports.append((port, service, banner))
                    print(f"[+] Port {port}/tcp open - {service} - {banner}")
            
            sock.close()
            
        except Exception as e:
            pass

    def grab_banner(self, sock, port):
        """Attempt to grab service banner"""
        try:
            if port in [21, 22, 23, 25, 110, 143]:
                banner = sock.recv(1024).decode().strip()
                return banner[:50] if banner else "No banner"
            elif port in [80, 8080]:
                sock.send(b"GET / HTTP/1.1\r\nHost: " + self.target.encode() + b"\r\n\r\n")
                banner = sock.recv(1024).decode().strip()
                return banner.split('\n')[0][:50] if banner else "No banner"
            else:
                return "Banner not grabbed"
        except:
            return "Banner not available"

    def ping_host(self):
        """Check if host is alive"""
        param = '-n' if platform.system().lower() == 'windows' else '-c'
        command = ['ping', param, '1', self.target]
        
        try:
            result = subprocess.run(command, capture_output=True, timeout=5)
            return result.returncode == 0
        except:
            return False

    def scan_range(self, start_port, end_port):
        """Scan a range of ports using threading"""
        print(f"\n[*] Starting port scan on {self.target}")
        print(f"[*] Scanning ports {start_port}-{end_port}")
        print(f"[*] Using {self.threads} threads")
        print(f"[*] Scan started at {datetime.now()}")
        print("-" * 60)
        
        # Check if host is alive
        if not self.ping_host():
            print(f"[!] Warning: {self.target} appears to be down or not responding to ping")
            print("[*] Continuing with port scan anyway...")
        
        # Create thread pool
        threads = []
        
        for port in range(start_port, end_port + 1):
            # Limit concurrent threads
            while len(threads) >= self.threads:
                for t in threads[:]:
                    if not t.is_alive():
                        threads.remove(t)
            
            thread = threading.Thread(target=self.scan_port, args=(port,))
            thread.daemon = True
            thread.start()
            threads.append(thread)
        
        # Wait for all threads to complete
        for thread in threads:
            thread.join()
        
        # Display results
        self.display_results()

    def display_results(self):
        """Display scan results"""
        print("\n" + "=" * 60)
        print(f"[*] Scan completed at {datetime.now()}")
        print(f"[*] Total open ports found: {len(self.open_ports)}")
        
        if self.open_ports:
            print("\n[+] Open Ports Summary:")
            print("-" * 60)
            for port, service, banner in sorted(self.open_ports):
                print(f"Port {port:5d}/tcp | {service:15s} | {banner}")
        else:
            print("\n[-] No open ports found")
        
        print("=" * 60)

def resolve_hostname(target):
    """Resolve hostname to IP address"""
    try:
        ip = socket.gethostbyname(target)
        return ip
    except socket.gaierror:
        return None

def main():
    parser = argparse.ArgumentParser(
        description="Advanced Port Scanner with Service Detection",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python port_scanner.py -t 192.168.1.1
  python port_scanner.py -t example.com -p 1-1000
  python port_scanner.py -t 10.0.0.1 -p 80,443,8080 -T 200
        """
    )
    
    parser.add_argument('-t', '--target', required=True,
                       help='Target IP address or hostname')
    parser.add_argument('-p', '--ports', default='1-1000',
                       help='Port range (e.g., 1-1000) or specific ports (e.g., 80,443,8080)')
    parser.add_argument('-T', '--threads', type=int, default=100,
                       help='Number of threads (default: 100)')
    
    args = parser.parse_args()
    
    # Resolve hostname if necessary
    target_ip = resolve_hostname(args.target)
    if not target_ip:
        print(f"[!] Error: Could not resolve hostname '{args.target}'")
        sys.exit(1)
    
    if target_ip != args.target:
        print(f"[*] Resolved {args.target} to {target_ip}")
    
    # Parse port range
    try:
        if '-' in args.ports:
            start, end = map(int, args.ports.split('-'))
        elif ',' in args.ports:
            ports = list(map(int, args.ports.split(',')))
            start, end = min(ports), max(ports)
        else:
            start = end = int(args.ports)
    except ValueError:
        print("[!] Error: Invalid port specification")
        sys.exit(1)
    
    # Validate port range
    if not (1 <= start <= 65535) or not (1 <= end <= 65535):
        print("[!] Error: Port numbers must be between 1 and 65535")
        sys.exit(1)
    
    if start > end:
        print("[!] Error: Start port cannot be greater than end port")
        sys.exit(1)
    
    # Create scanner and run
    scanner = PortScanner(target_ip, args.threads)
    
    try:
        scanner.scan_range(start, end)
    except KeyboardInterrupt:
        print("\n[!] Scan interrupted by user")
        sys.exit(1)
    except Exception as e:
        print(f"\n[!] An error occurred: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()