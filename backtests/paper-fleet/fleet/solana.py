"""Pure-Python Solana helpers (read-only): base58, PDA derivation, pump.fun bonding-curve creator lookup.
Only uses the public JSON-RPC method getAccountInfo (read-only). No signing, no transactions."""
import hashlib, base64, struct

B58 = "123456789ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz"
PUMP_PROGRAM = "6EF8rrecthR5Dkzon8Nwu78hRvfCKubJ14M5uBEwF6P"

def b58decode(s: str) -> bytes:
    n = 0
    for ch in s:
        n = n * 58 + B58.index(ch)
    raw = n.to_bytes((n.bit_length() + 7) // 8, "big") if n else b""
    pad = len(s) - len(s.lstrip("1"))
    return b"\x00" * pad + raw

def b58encode(b: bytes) -> str:
    n = int.from_bytes(b, "big"); out = ""
    while n:
        n, r = divmod(n, 58); out = B58[r] + out
    pad = len(b) - len(b.lstrip(b"\x00"))
    return "1" * pad + out

# ed25519 on-curve check (point decompression)
_P = 2**255 - 19
_D = (-121665 * pow(121666, _P - 2, _P)) % _P

def _on_curve(b32: bytes) -> bool:
    y = int.from_bytes(b32, "little") & ((1 << 255) - 1)
    if y >= _P:
        return False
    y2 = y * y % _P
    u = (y2 - 1) % _P; v = (_D * y2 + 1) % _P
    x2 = u * pow(v, _P - 2, _P) % _P
    if x2 == 0:
        return True
    return pow(x2, (_P - 1) // 2, _P) == 1

def find_program_address(seeds, program_id: str):
    pid = b58decode(program_id)
    for bump in range(255, -1, -1):
        h = hashlib.sha256(b"".join(seeds) + bytes([bump]) + pid + b"ProgramDerivedAddress").digest()
        if not _on_curve(h):
            return b58encode(h), bump
    raise ValueError("no PDA")

def bonding_curve_address(mint: str) -> str:
    return find_program_address([b"bonding-curve", b58decode(mint)], PUMP_PROGRAM)[0]

def pump_creator(client, mint: str):
    """Return (creator_or_None, note). pump.fun BondingCurve layout: 8-byte discriminator, 5 x u64 reserves/supply,
    bool complete, then 32-byte creator (field exists only on curves created/extended after pump.fun's 2025 update)."""
    bc = bonding_curve_address(mint)
    res = client.solana_rpc("getAccountInfo", [bc, {"encoding": "base64"}])
    val = (res or {}).get("value")
    if not val:
        return None, "no bonding-curve account (not a pump.fun mint, or closed)"
    if val.get("owner") != PUMP_PROGRAM:
        return None, "bonding-curve owner mismatch"
    data = base64.b64decode(val["data"][0])
    if len(data) < 81:
        return None, f"bonding-curve account has no creator field ({len(data)} bytes)"
    creator = b58encode(data[49:81])
    if creator == "11111111111111111111111111111111":
        return None, "creator field empty"
    return creator, "ok"
