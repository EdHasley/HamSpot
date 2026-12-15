import unittest
from crossmode.timing import FrameQueue, FRAME_NS, realtime_candidate

class TimingTests(unittest.TestCase):
    def test_budget(self):
        self.assertTrue(realtime_candidate(5_000_000, 6_000_000, 4_000_000))
        self.assertFalse(realtime_candidate(8_000_000, 8_000_000, 4_000_000))
        with self.assertRaises(ValueError):
            realtime_candidate(-1, 0, 0)

    def test_overflow(self):
        q = FrameQueue(2, lambda: 0)
        for frame in (b'a', b'b', b'c'):
            q.push(frame)
        self.assertEqual(q.dropped, 1)
        self.assertEqual(q.pop(), b'b')
        self.assertEqual(q.pop(), b'c')
        self.assertIsNone(q.pop())

    def test_expiry(self):
        now = [0]
        q = FrameQueue(2, lambda: now[0])
        q.push(b'a')
        now[0] = 2 * FRAME_NS
        self.assertIsNone(q.pop())
        self.assertEqual(q.dropped, 1)

if __name__ == '__main__':
    unittest.main()
