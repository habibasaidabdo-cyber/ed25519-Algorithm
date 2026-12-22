import random
from encoding_hashing import text_to_int, hashing
from apply_double_and_add_method import apply_double_and_add_method
from add_points import add_points
from parameters import p, a, d, G, L
def verify_signature(message, R, s, public_key):
    message_int = text_to_int(message)

    h = hashing(R[0] + public_key[0] + message_int) % L

    P1 = apply_double_and_add_method(G, s, a, d, p)

    h_public_key = apply_double_and_add_method(public_key, h, a, d, p)

    P2 = add_points(R, h_public_key, a, d, p)

    return P1 == P2