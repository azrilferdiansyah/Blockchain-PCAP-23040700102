import hashlib
import os
from datetime import datetime
from scapy.all import rdpcap

def calculate_sha256(file_path):
    sha256 = hashlib.sha256()
    with open(file_path, "rb") as f:
        while chunk := f.read(4096):
            sha256.update(chunk)
    return sha256.hexdigest()

class Block:
    def __init__(self, index, timestamp, evidence_file,
                 packet_count, evidence_hash, previous_hash):

        self.index = index
        self.timestamp = timestamp
        self.evidence_file = evidence_file
        self.packet_count = packet_count
        self.evidence_hash = evidence_hash
        self.previous_hash = previous_hash

        self.block_hash = self.calculate_hash()

    def calculate_hash(self):
        data = (
            str(self.index)
            + str(self.timestamp)
            + str(self.evidence_file)
            + str(self.packet_count)
            + str(self.evidence_hash)
            + str(self.previous_hash)
        )

        return hashlib.sha256(data.encode()).hexdigest()


class Blockchain:

    def __init__(self):
        self.chain = [self.create_genesis_block()]

    def create_genesis_block(self):
        return Block(
            0,
            str(datetime.now()),
            "GENESIS",
            0,
            "0",
            "0"
        )

    def add_block(self, evidence_file,
                  packet_count,
                  evidence_hash):

        previous = self.chain[-1]

        block = Block(
            len(self.chain),
            str(datetime.now()),
            evidence_file,
            packet_count,
            evidence_hash,
            previous.block_hash
        )

        self.chain.append(block)

    def validate(self):

        for i in range(1, len(self.chain)):

            current = self.chain[i]
            previous = self.chain[i - 1]

            if current.previous_hash != previous.block_hash:
                return False

            if current.calculate_hash() != current.block_hash:
                return False

        return True


blockchain = Blockchain()

evidence_folder = "../evidence"

print("\n===== HASHING RESULT =====\n")

for file in sorted(os.listdir(evidence_folder)):

    if file.endswith(".pcap"):

        path = os.path.join(evidence_folder, file)

        packets = rdpcap(path)

        packet_count = len(packets)

        file_size = os.path.getsize(path)

        sha256_hash = calculate_sha256(path)

        print(f"File         : {file}")
        print(f"Packet Count : {packet_count}")
        print(f"File Size    : {file_size} bytes")
        print(f"SHA256       : {sha256_hash}")
        print("-" * 80)

        blockchain.add_block(
            file,
            packet_count,
            sha256_hash
        )

print("\n===== BLOCKCHAIN =====\n")

for block in blockchain.chain:

    print(vars(block))
    print()

print("\n===== VALIDATION =====\n")

if blockchain.validate():
    print("Blockchain Validation : VALID")
else:
    print("Blockchain Validation : INVALID")