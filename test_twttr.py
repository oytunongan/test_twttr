from twttr import shorten

def main():
    test_shorten()


def test_shorten():
    assert shorten("bAaB") == "bB"
    assert shorten("bA1,a B") == "b1, B"


if __name__ == "__main__":
    main()
