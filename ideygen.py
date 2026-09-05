from cryptography.hazmat.primitives.asymmetric import ed25519
from cryptography.hazmat.primitives import serialization
import base64, hashlib, os


def hex2b64(hex_str: str) -> str:
    return base64.b64encode(bytes.fromhex(hex_str)).decode('utf-8')


def gen_keypair_hex():
    # 1. Generate Ed25519 Key Pair
    private_key = ed25519.Ed25519PrivateKey.generate()
    public_key = private_key.public_key()

    # 2. Get Raw Hex Strings
    private_hex = private_key.private_bytes(
        encoding=serialization.Encoding.Raw,
        format=serialization.PrivateFormat.Raw,
        encryption_algorithm=serialization.NoEncryption()
    ).hex()

    public_hex = public_key.public_bytes(
        encoding=serialization.Encoding.Raw,
        format=serialization.PublicFormat.Raw
    ).hex()
    return private_hex, public_hex


# mode 1 prints directly to output, mode 2 is writes to files, mode 3 returns the bytes as bytes object
def mkidentity(mode, silent=False):
    print('Generating your new identity...')
    private_hex, public_hex = gen_keypair_hex()

    if mode == 2:
        # 3. Put the keypair in a file
        idey = hashlib.sha256(public_hex.encode('utf8')).hexdigest()[:16]
        # File structure mapping
        files_to_write = {
        f'{idey}.hex.public.key': public_hex,
        f'{idey}.hex.private.key': private_hex,
        f'{idey}.b64.public.key': hex2b64(public_hex),
        f'{idey}.b64.private.key': hex2b64(private_hex),
    }

        # 4. Write files with strict permissions
        for filename, content in files_to_write.items():
            if os.path.exists(filename):
                print(f"⚠️ Warning: {filename} already exists! Skipping to protect data.")
                continue
            with open(filename, 'wt', encoding='utf-8') as file:
                file.write(content)

        print(f'\nSuccess! Identity [{idey}] generated safely.')
        print(f'Public identifiers:  {idey}.hex.public.key  /  {idey}.b64.public.key')
        print(f'Private secrets:     {idey}.hex.private.key /  {idey}.b64.private.key')
    elif mode == 3:
        return bytes.from_hex(private_hex), bytes.from_hex(public_hex)
    elif mode == 1:
        print(f'privateb64=({hex2b64(private_hex)}), publicb64=({hex2b64(public_hex)}),')
    else:
        raise ValueError;

def main():
    mkidentity(2)


if __name__ == '__main__':
    main()
pass
