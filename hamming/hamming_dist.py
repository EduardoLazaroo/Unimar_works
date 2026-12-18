def calc_distancia(x, y):
    """Conta quantos bits diferem entre dois inteiros de até 32 bits."""
    count = 0
    resultado = x ^ y
    for i in range(32):
        if (resultado >> i) & 1 == 1:
            count += 1

    return count


if __name__ == "__main__":
    print(calc_distancia(30, 50))
