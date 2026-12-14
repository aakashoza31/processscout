import sand3d as s3d
HALF_LENGTH = 60
BASE_TOP = 0
BASE_BOTTOM = -5
HEIGHT = 22
DEPTH = 3
Z_OFFSET = 25
base = s3d.box("base", 2 * HALF_LENGTH, BASE_TOP - BASE_BOTTOM, DEPTH)
s3d.at(base, y=(BASE_BOTTOM + BASE_TOP) / 2 - (HEIGHT + abs(BASE_BOTTOM)) / 2)
UPRIGHTS = [(-60, -57), (-42, -39), (-27, -24), (-9, -6), (9, 12), (27, 30), (45, 48), (57, 60)]
BARS = [(-57, -50.75), (-39, -27), (-6, 6), (12, 24), (30, 42), (48, 60)]
for x0, x1 in UPRIGHTS:
    p = s3d.box("upright", x1 - x0, HEIGHT, DEPTH)
    s3d.at(p, x=(x0 + x1) / 2, y=HEIGHT / 2 - (HEIGHT + abs(BASE_BOTTOM)) / 2)
    s3d.join(base, p)
for bottom in [2, 10.5, 19]:
    for x0, x1 in BARS:
        p = s3d.box("bar", x1 - x0, 3, DEPTH)
        s3d.at(p, x=(x0 + x1) / 2, y=bottom + 1.5 - (HEIGHT + abs(BASE_BOTTOM)) / 2)
        s3d.join(base, p)