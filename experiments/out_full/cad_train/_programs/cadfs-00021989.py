import sand3d as s3d

DISK_RADIUS = 10.0
DISK_DEPTH = 6.59
BOSS_RADIUS = 4.09
BOSS_DEPTH = 8.59
HOLE_RADIUS = 1.855
CENTER_HOLE_RADIUS = 1.5
HOLE_CUT_DEPTH = BOSS_DEPTH
# Rounded to 0.01 mm: the six measured hole centres relative to the disk centre.
HOLE_CENTERS = [(0.03, 6.04), (-5.22, 3.05), (-5.25, -3.00), (-0.03, -6.04), (5.22, -3.05), (5.25, 3.00)]

body = s3d.at(s3d.cylinder("body", DISK_RADIUS * 2, DISK_DEPTH), z=(BOSS_DEPTH - DISK_DEPTH) / 2)
boss = s3d.cylinder("boss", BOSS_RADIUS * 2, BOSS_DEPTH)
s3d.join(body, boss)
s3d.hole(body, HOLE_RADIUS * 2, on=HOLE_CENTERS, depth=HOLE_CUT_DEPTH)
