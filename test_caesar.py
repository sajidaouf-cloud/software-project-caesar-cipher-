import time
import unittest
from caesar import encrypt, decrypt, valid_key, valid_message


class TestEncryptDecrypt(unittest.TestCase):
    def test_encrypt_example(self):
        self.assertEqual(encrypt("HELLO", 3), "KHOOR")

    def test_decrypt_example(self):
        self.assertEqual(decrypt("KHOOR", 3), "HELLO")

    def test_lowercase_and_uppercase(self):
        self.assertEqual(encrypt("AbC", 3), "DeF")

    def test_wrap_around(self):
        self.assertEqual(encrypt("xyz XYZ", 3), "abc ABC")

    def test_non_letters_unchanged(self):
        self.assertEqual(encrypt("Hi 123, #!?", 5), "Mn 123, #!?")

    def test_round_trip_all_keys(self):
        text = "Hello World 2026! @Pharos"
        for key in range(1, 26):
            self.assertEqual(decrypt(encrypt(text, key), key), text)

    def test_long_message_is_fast(self):
        text = "Hello World " * 100000
        start = time.time()
        result = encrypt(text, 7)
        self.assertLess(time.time() - start, 10)
        self.assertEqual(decrypt(result, 7), text)


class TestValidation(unittest.TestCase):
    def test_valid_keys(self):
        for k in ["1", "13", "25", " 5 "]:
            self.assertTrue(valid_key(k))

    def test_invalid_keys(self):
        for k in ["0", "-3", "26", "100", "abc", "3.5", "", "٣"]:
            self.assertFalse(valid_key(k))

    def test_message(self):
        self.assertTrue(valid_message("hi"))
        self.assertFalse(valid_message(""))
        self.assertFalse(valid_message("   "))


if __name__ == "__main__":
    unittest.main()
