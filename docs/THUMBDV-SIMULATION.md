# Initial single-ThumbDV timing simulation

Three logic checks passed in a local Python reproduction of the committed timing implementation: budget admission (including negative duration rejection), queue overflow, and expiry. This is not a hardware or full repository integration test.

A deterministic virtual-clock simulation supplied 3000 frames at 20 ms intervals over 60 seconds, with a queue capacity of three. Fixed service times gave:

| Service ms | Accepted for processing | Dropped | Remaining |
|---|---:|---:|---:|
|15|3000|0|0|
|19|3000|0|0|
|20|3000|0|0|
|25|2400|597|3|
|40|1500|1497|3|

20 ms has no headroom; target 15 ms or less provisionally. These assumed service times are not measured ThumbDV latency. No AMBE audio, USB serial, DMR burst scheduling, RF, or end-to-end transcoding was tested. Next: protocol emulator and actual device latency measurement.
