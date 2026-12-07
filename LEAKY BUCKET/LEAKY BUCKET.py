import random
import time

N = 10

# Generate random packet sizes
packets = [random.randint(1, 6) * 10 for i in range(N)]

for i in range(N):
    print("Packet[{}]: {} bytes".format(i, packets[i]))

rate = int(input("\nEnter the Output rate: "))
bucket = int(input("Enter the Bucket Size: "))

remaining = 0

for packet in packets:
    print("\nIncoming packet:", packet)

    if remaining + packet <= bucket:
        remaining += packet
        print("Bucket contains:", remaining, "bytes")
    else:
        print("Packet dropped")

    if remaining > 0:
        sent = min(remaining, rate)
        remaining -= sent
        print("Transmitted:", sent, "bytes")
        print("Remaining:", remaining, "bytes")
    else:
        print("No packets to transmit !!")

    time.sleep(1)

print("\nTransmission completed")
