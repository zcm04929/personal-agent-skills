import unittest

from sequence_integrity import missing_sequences


class MissingSequencesTests(unittest.TestCase):
    def test_inclusive_window_with_unsorted_duplicates(self):
        self.assertEqual(missing_sequences([15, 12, 12, 8, 20], 10, 15), [10, 11, 13, 14])

    def test_no_packets_and_negative_window(self):
        self.assertEqual(missing_sequences([], -2, 0), [-2, -1, 0])

    def test_full_window(self):
        self.assertEqual(missing_sequences([2, 1, 0, 1], 0, 2), [])

    def test_single_id_window(self):
        self.assertEqual(missing_sequences([], 7, 7), [7])
        self.assertEqual(missing_sequences([7], 7, 7), [])

    def test_one_shot_iterable(self):
        self.assertEqual(missing_sequences(iter([4]), 3, 5), [3, 5])

    def test_reversed_window(self):
        with self.assertRaises(ValueError):
            missing_sequences([], 4, 3)

    def test_invalid_endpoint_type(self):
        for start, end in [(False, 1), (1, True), (1.0, 2), (1, "2"), (4.0, 3)]:
            with self.subTest(start=start, end=end), self.assertRaises(TypeError):
                missing_sequences([], start, end)

    def test_invalid_packet_after_full_coverage(self):
        with self.assertRaises(TypeError):
            missing_sequences([1, True], 1, 1)

    def test_invalid_packet_outside_window(self):
        with self.assertRaises(TypeError):
            missing_sequences([99.0], 1, 3)

    def test_integer_subclass_uses_its_numeric_value(self):
        class UnhashableInteger(int):
            __hash__ = None

        self.assertEqual(missing_sequences([UnhashableInteger(2)], UnhashableInteger(1), 3), [1, 3])


if __name__ == "__main__":
    unittest.main()
