from add_points import add_points

def apply_double_and_add_method(Q, k, a, d, p):

    addition_point= Q
    k_binary = bin(k)[2: ]
    
    for i in range(1, len(k_binary)):
        current_bit = k_binary[i:i+1]

        addition_point = add_points(addition_point,addition_point, a, d, p)

        if current_bit== "1":
            addition_point = add_points(addition_point,Q , a, d, p)
            
    return addition_point
