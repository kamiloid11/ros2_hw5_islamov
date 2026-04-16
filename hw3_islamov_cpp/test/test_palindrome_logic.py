def test_palindrome_logic():
    def is_palindrome(n):
        s = str(n)
        return s == s[::-1]
    
    assert is_palindrome(121) == True
    assert is_palindrome(123) == False
