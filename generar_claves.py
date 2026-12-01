import base64
import ecdsa

def generate_vapid_keypair():
    """Genera un par de claves para VAPID"""
    pk = ecdsa.SigningKey.generate(curve=ecdsa.NIST256p)
    vk = pk.get_verifying_key()
    return {
        'private_key': base64.urlsafe_b64encode(pk.to_string()).strip(b"=").decode(),
        'public_key': base64.urlsafe_b64encode(b"\x04" + vk.to_string()).strip(b"=").decode()
    }

if __name__ == "__main__":
    keys = generate_vapid_keypair()
    print("\n=== CLAVES VAPID GENERADAS ===\n")
    print(f"VAPID_PUBLIC_KEY = \"{keys['public_key']}\"")
    print(f"VAPID_PRIVATE_KEY = \"{keys['private_key']}\"")
    print("\nCopiá y pegá estos valores en tu settings.py dentro de WEBPUSH_SETTINGS.\n")