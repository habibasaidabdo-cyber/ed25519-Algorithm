
def add_points(P, Q, a, d, p):

    x1, y1 = P
    x2, y2 = Q
    
    x3 = (((x1 * y2 + y1 * x2) % p) * pow(1 + d * x1 * x2 * y1 * y2, -1, p)) % p
    y3 = (((y1 * y2 - a * x1 * x2) % p) * pow(1 - d * x1 * x2 * y1 * y2, -1, p)) % p
    
    assert(a * x3 * x3 + y3 * y3) % p == (1 + d * x3 * x3 * y3 * y3) % p
    return x3, y3 