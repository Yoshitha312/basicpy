# ----------------------------
# Simplified DES (S-DES) in Python
# ----------------------------

# Permutation helper
def permute(bits, table):
    return [bits[i-1] for i in table]

# Circular left shift
def left_shift(bits, n):
    return bits[n:] + bits[:n]

# Key generation (K1, K2)
def generate_keys(key):
    P10 = [3,5,2,7,4,10,1,9,8,6]
    P8  = [6,3,7,4,8,5,10,9]

    key_p10 = permute(key, P10)
    left, right = key_p10[:5], key_p10[5:]

    # 1-bit shift → K1
    left, right = left_shift(left,1), left_shift(right,1)
    K1 = permute(left+right, P8)

    # 2-bit shift → K2
    left, right = left_shift(left,2), left_shift(right,2)
    K2 = permute(left+right, P8)

    return K1, K2

# S-Boxes
S0 = [[1,0,3,2],[3,2,1,0],[0,2,1,3],[3,1,3,2]]
S1 = [[0,1,2,3],[2,0,1,3],[3,0,1,0],[2,1,0,3]]

def sbox(bits, sbox):
    row = int(str(bits[0])+str(bits[3]),2)
    col = int(str(bits[1])+str(bits[2]),2)
    val = sbox[row][col]
    return [int(x) for x in format(val,"02b")]

# Round function (F)
def fk(bits, key):
    EP = [4,1,2,3,2,3,4,1]
    P4 = [2,4,3,1]

    left, right = bits[:4], bits[4:]
    right_exp = permute(right, EP)

    # XOR with subkey
    xor_out = [r ^ k for r,k in zip(right_exp,key)]

    # Split into 2 halves for S-boxes
    left_xor, right_xor = xor_out[:4], xor_out[4:]

    s0_out = sbox(left_xor, S0)
    s1_out = sbox(right_xor, S1)

    s_out = permute(s0_out+s1_out, P4)

    left_res = [l ^ s for l,s in zip(left,s_out)]

    return left_res + right

# Swap halves
def switch(bits):
    return bits[4:] + bits[:4]

# Encryption
def encrypt(plaintext, K1, K2):
    IP = [2,6,3,1,4,8,5,7]
    IP_inv = [4,1,3,5,7,2,8,6]

    state = permute(plaintext, IP)
    state = fk(state, K1)
    state = switch(state)
    state = fk(state, K2)
    ciphertext = permute(state, IP_inv)
    return ciphertext

# Decryption (reverse keys)
def decrypt(ciphertext, K1, K2):
    IP = [2,6,3,1,4,8,5,7]
    IP_inv = [4,1,3,5,7,2,8,6]

    state = permute(ciphertext, IP)
    state = fk(state, K2)
    state = switch(state)
    state = fk(state, K1)
    plaintext = permute(state, IP_inv)
    return plaintext

# ----------------------------
# Main Program
# ----------------------------
if __name__ == "__main__":
    # Input 10-bit key and 8-bit plaintext
    key_input = input("Enter 10-bit key: ")
    plaintext_input = input("Enter 8-bit plaintext: ")

    key = [int(x) for x in key_input]
    plaintext = [int(x) for x in plaintext_input]

    # Generate subkeys
    K1, K2 = generate_keys(key)
    print("K1 =", K1)
    print("K2 =", K2)

    # Encryption
    ciphertext = encrypt(plaintext, K1, K2)
    print("Ciphertext =", ciphertext)

    # Decryption
    decrypted = decrypt(ciphertext, K1, K2)
    print("Decrypted Plaintext =", decrypted)
