def classify_mc_transaction(tx):
    entry_mode = tx.get("entry_mode", "").upper()
    cvm = tx.get("cvm", "").upper()
    mti = tx.get("mti", "")
    ecommerce = tx.get("ecommerce_flag", False)

    if "PIN" in cvm or "PIN" in entry_mode:
        return "PINNED"

    if mti.startswith(("01", "02")) and cvm in ("NONE", "", "NO_CVM"):
        return "PINLESS"

    if ecommerce or cvm in ("3DS", "3DS_RBA", "TOKEN_CRYPTO"):
        return "ISSUER"

    return "ISSUER"