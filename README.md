# Mini Blockchain

This repository contains a minimal, fully functional blockchain implementation in Python. It demonstrates core blockchain concepts such as block linking, hashing, proof-of-work mining, and chain validation.

## Requirements

- Python 3.9+ (comes with the standard library modules used here)

## Usage

1.To run the scropt type:

   ```
   python blockchain.py
   ```
1.1 On mac

   ```
   python3 blockchain.py
   ```


2. The script will:
   - Mine a genesis block.
   - Add two more blocks containing toy transaction data.
   - Print the validity of the chain and show each block’s details.

## Implementation Overview

- `Block` class: Holds block data, computes SHA-256 hashes, and mines by iterating the nonce until the hash starts with the configured prefix.
- `Blockchain` class: Manages the list of blocks, creates the genesis block, adds new blocks via `add_block(data)`, and validates the entire chain with `is_chain_valid()`.
- Proof-of-work: Controlled via the `difficulty_prefix` argument (default `"0"`). A block is valid only when its hash starts with this prefix.

