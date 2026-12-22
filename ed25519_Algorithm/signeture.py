import random
from encoding_hashing import text_to_int, hashing
from apply_double_and_add_method import apply_double_and_add_method
from parameters import p, a, d, G, L


def sign_message(message, private_key, public_key):
    message_int = text_to_int(message)
    r = hashing(message_int) % L
    
    R = apply_double_and_add_method(G, r, a, d, p)

    h = hashing(R[0] + public_key[0] + message_int) % L

    s = (r + h * private_key) % L

    return R, s
