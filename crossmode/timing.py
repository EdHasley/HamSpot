"""Hardware-independent 20 ms frame timing primitives; not a radio bridge."""
from collections import deque
from time import monotonic_ns

FRAME_NS = 20_000_000

class FrameQueue:
    def __init__(self, capacity=3, clock=monotonic_ns):
        if capacity < 1:
            raise ValueError("capacity must be positive")
        self.capacity = capacity
        self.clock = clock
        self.frames = deque()
        self.dropped = 0

    def push(self, frame):
        now = self.clock()
        self.expire(now)
        if len(self.frames) >= self.capacity:
            self.frames.popleft()
            self.dropped += 1
        self.frames.append((now, bytes(frame)))

    def expire(self, now):
        while self.frames and now - self.frames[0][0] >= self.capacity * FRAME_NS:
            self.frames.popleft()
            self.dropped += 1

    def pop(self):
        self.expire(self.clock())
        return self.frames.popleft()[1] if self.frames else None

def realtime_candidate(decode_ns, encode_ns, switch_ns, overhead_ns=0):
    """Necessary, not sufficient, condition for one-device operation.
    switch_ns must include all rate changes per frame.
    """
    times = (decode_ns, encode_ns, switch_ns, overhead_ns)
    if any(t < 0 for t in times):
        raise ValueError("negative duration")
    return sum(times) < FRAME_NS
