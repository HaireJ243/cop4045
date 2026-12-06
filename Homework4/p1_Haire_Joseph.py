M = 2 ** 32  # modulus
A = 22695477 # multiplier
C = 1        # increment

# Part A
class RdnSeq:
    """Iterator that produces n pseudo-random numbers starting from seed x0.
        If n < 0 the sequence never ends."""

    def __init__(self, x0, n):

        self.x     = x0 # current val
        self.n     = n  # number of #'s to make
        self.count = 0  # #'s made

    def __iter__(self):
        return self

    def __next__(self):

        if self.n >= 0 and self.count >= self.n: # stop if positive and # made
            raise StopIteration
        self.x = (A * self.x + C) % M
        self.count += 1
        return self.x

# Part B

def rnd_gen(x0, n):
    """Generator that yields n pseudo-random numbers starting from seed x0.
        If n < 0 the sequence never ends."""

    x     = x0
    count = 0

    while n < 0 or count < n:

        x = (A * x + C) % M
        count += 1
        yield x

def main():
    print("Class:   ", [i for i in RdnSeq(2, 10)]) # first 10 random #'s using class
    print("Generator:   ", [i for i in rnd_gen(2, 10)]) # first 10 random #'s using function

if __name__ == "__main__":
    main()


