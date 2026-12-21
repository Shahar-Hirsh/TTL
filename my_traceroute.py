import warnings
warnings.filterwarnings("ignore")  # ignore warning about scapy in cmd

from scapy.all import *
import sys
import socket


req = sys.argv
if not len(req) == 2:
    print("the request should only have 2 parts!!!! - file_Name Ip ")
else:

    # Check if the address is valid
    try:
        socket.gethostbyname(req[1])
    except socket.gaierror:
        print("Invalid address!")
    else:
        times = 0
        while True:
            times +=1

            # Stop if the maximum number of hops is reached
            if times >= 30:
                print("there is a problem in the routers")
                break

            tracert_packet = IP(ttl=times, dst=req[-1]) / ICMP(id=1)
            start = time.time()
            tracert_response = sr1(tracert_packet, timeout = 2, verbose=0)
            end = time.time()
            result =  int((end - start) * 1000)

            if tracert_response:
                if tracert_response[ICMP].type == 0:
                    break
                print(f"{times:>2}.    {result:>3} ms    {tracert_response[IP].src}")#more symmetrical print
            else:
                print(f"{times:>2}.    {'*':>6}    {'*'}")#more symmetrical print

        print("finished")