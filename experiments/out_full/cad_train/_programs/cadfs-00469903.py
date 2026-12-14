import sand3d as s3d

SIDE = 482.6
CORNER_OFFSET = 25.4

LOW = -SIDE / 2
HIGH = SIDE / 2
CUT = HIGH - CORNER_OFFSET
PROFILE = [
    (LOW, LOW),
    (HIGH, LOW),
    (HIGH, CUT),
    (CUT, HIGH),
    (LOW, HIGH),
]

shape = s3d.extrude("clipped cube", PROFILE, SIDE)