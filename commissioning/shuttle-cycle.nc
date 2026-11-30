(Shuttle cycle - bench-session.md section 4, the all-four-at-max reading)
(All four motors shuttle 20 mm out and back, 50 cycles, as G0 rapids.)
(Y is ganged - Y2 follows the Y word from the M3 output, so three axis words drive four motors.)
(G0 takes its speed and acceleration from the controller settings - $110-$112)
(and $120-$122. Set those to the machine's intended values before running, or)
(the current reading measures the wrong configuration.)
(The motors are mounted in the machine now - the axes really move 20 mm each way.)
(Start every axis mid-travel with room both directions.)
(The point is to spend the whole run accelerating and decelerating, which is)
(where a stepper's draw peaks. If the clamp meter settles to a steady value)
(mid-move, the axes are cruising - shrink the 20 until it stops doing that.)
G21
G91
G0 X20 Y20 Z20
G0 X-20 Y-20 Z-20
G0 X20 Y20 Z20
G0 X-20 Y-20 Z-20
G0 X20 Y20 Z20
G0 X-20 Y-20 Z-20
G0 X20 Y20 Z20
G0 X-20 Y-20 Z-20
G0 X20 Y20 Z20
G0 X-20 Y-20 Z-20
G0 X20 Y20 Z20
G0 X-20 Y-20 Z-20
G0 X20 Y20 Z20
G0 X-20 Y-20 Z-20
G0 X20 Y20 Z20
G0 X-20 Y-20 Z-20
G0 X20 Y20 Z20
G0 X-20 Y-20 Z-20
G0 X20 Y20 Z20
G0 X-20 Y-20 Z-20
G0 X20 Y20 Z20
G0 X-20 Y-20 Z-20
G0 X20 Y20 Z20
G0 X-20 Y-20 Z-20
G0 X20 Y20 Z20
G0 X-20 Y-20 Z-20
G0 X20 Y20 Z20
G0 X-20 Y-20 Z-20
G0 X20 Y20 Z20
G0 X-20 Y-20 Z-20
G0 X20 Y20 Z20
G0 X-20 Y-20 Z-20
G0 X20 Y20 Z20
G0 X-20 Y-20 Z-20
G0 X20 Y20 Z20
G0 X-20 Y-20 Z-20
G0 X20 Y20 Z20
G0 X-20 Y-20 Z-20
G0 X20 Y20 Z20
G0 X-20 Y-20 Z-20
G0 X20 Y20 Z20
G0 X-20 Y-20 Z-20
G0 X20 Y20 Z20
G0 X-20 Y-20 Z-20
G0 X20 Y20 Z20
G0 X-20 Y-20 Z-20
G0 X20 Y20 Z20
G0 X-20 Y-20 Z-20
G0 X20 Y20 Z20
G0 X-20 Y-20 Z-20
G0 X20 Y20 Z20
G0 X-20 Y-20 Z-20
G0 X20 Y20 Z20
G0 X-20 Y-20 Z-20
G0 X20 Y20 Z20
G0 X-20 Y-20 Z-20
G0 X20 Y20 Z20
G0 X-20 Y-20 Z-20
G0 X20 Y20 Z20
G0 X-20 Y-20 Z-20
G0 X20 Y20 Z20
G0 X-20 Y-20 Z-20
G0 X20 Y20 Z20
G0 X-20 Y-20 Z-20
G0 X20 Y20 Z20
G0 X-20 Y-20 Z-20
G0 X20 Y20 Z20
G0 X-20 Y-20 Z-20
G0 X20 Y20 Z20
G0 X-20 Y-20 Z-20
G0 X20 Y20 Z20
G0 X-20 Y-20 Z-20
G0 X20 Y20 Z20
G0 X-20 Y-20 Z-20
G0 X20 Y20 Z20
G0 X-20 Y-20 Z-20
G0 X20 Y20 Z20
G0 X-20 Y-20 Z-20
G0 X20 Y20 Z20
G0 X-20 Y-20 Z-20
G0 X20 Y20 Z20
G0 X-20 Y-20 Z-20
G0 X20 Y20 Z20
G0 X-20 Y-20 Z-20
G0 X20 Y20 Z20
G0 X-20 Y-20 Z-20
G0 X20 Y20 Z20
G0 X-20 Y-20 Z-20
G0 X20 Y20 Z20
G0 X-20 Y-20 Z-20
G0 X20 Y20 Z20
G0 X-20 Y-20 Z-20
G0 X20 Y20 Z20
G0 X-20 Y-20 Z-20
G0 X20 Y20 Z20
G0 X-20 Y-20 Z-20
G0 X20 Y20 Z20
G0 X-20 Y-20 Z-20
G0 X20 Y20 Z20
G0 X-20 Y-20 Z-20
G90
M30
