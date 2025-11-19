import hashlib
import json
import time
from dataclasses import dataclass, field
from typing import Any, List


def _serialize_data(data: Any) -> str:
    """
    Convert the data payload into a deterministic string representation so that
    hashing the same logical block yields the same digest.
    """
    if isinstance(data, (dict, list, tuple)):
        return json.dumps(data, sort_keys=True)
    return str(data)


@dataclass
class Block:
    index: int
    timestamp: float
    data: Any
    previous_hash: str
    nonce: int = 0
    hash: str = field(init=False)

    def __post_init__(self) -> None:
        self.hash = self.compute_hash()

    def compute_hash(self) -> str:
        block_string = f"{self.index}{self.timestamp}{_serialize_data(self.data)}{self.previous_hash}{self.nonce}"
        return hashlib.sha256(block_string.encode("utf-8")).hexdigest()

    def mine_until_valid(self, difficulty_prefix: str) -> None:
        while not self.hash.startswith(difficulty_prefix):
            self.nonce += 1
            self.hash = self.compute_hash()


class Blockchain:
    def __init__(self, difficulty_prefix: str = "0") -> None:
        self.difficulty_prefix = difficulty_prefix
        self.chain: List[Block] = [self._create_genesis_block()]

    def _create_genesis_block(self) -> Block:
        genesis_block = Block(
            index=0,
            timestamp=time.time(),
            data="Genesis Block",
            previous_hash="0",
        )
        genesis_block.mine_until_valid(self.difficulty_prefix)
        return genesis_block

    @property
    def last_block(self) -> Block:
        return self.chain[-1]

    def add_block(self, data: Any) -> Block:
        new_block = Block(
            index=len(self.chain),
            timestamp=time.time(),
            data=data,
            previous_hash=self.last_block.hash,
        )
        new_block.mine_until_valid(self.difficulty_prefix)
        self.chain.append(new_block)
        return new_block

    def is_chain_valid(self) -> bool:
        if not self.chain:
            return True

        difficulty = self.difficulty_prefix

        for i in range(1, len(self.chain)):
            current = self.chain[i]
            previous = self.chain[i - 1]

            if current.previous_hash != previous.hash:
                return False

            if current.compute_hash() != current.hash:
                return False

            if not current.hash.startswith(difficulty):
                return False

        genesis = self.chain[0]
        return genesis.hash.startswith(difficulty) and genesis.compute_hash() == genesis.hash


def demo() -> None:
    blockchain = Blockchain(difficulty_prefix="00")
    blockchain.add_block({"sender": "Alice", "recipient": "Bob", "amount": 10})
    blockchain.add_block({"sender": "Bob", "recipient": "Charlie", "amount": 5})

    print("Blockchain is valid:", blockchain.is_chain_valid())

    #tampering the blockchain
    blockchain.chain[1].data = {"sender": "Alice", "recipient": "Bob", "amount": 1000}  # changed amount


    for block in blockchain.chain:
        print(
            f"Index: {block.index}, "
            f"Nonce: {block.nonce}, "
            f"Hash: {block.hash}, "
            f"Prev: {block.previous_hash}"
        )
    #checking the validity of the blockchain after tampering
    print("Blockchain is valid after tampering:", blockchain.is_chain_valid())

if __name__ == "__main__":
    demo()

