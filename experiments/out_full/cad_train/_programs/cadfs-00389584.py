import sand3d as s3d

SIDE = 50.8
HEIGHT = 7.62
WALL = 1.27
RIB_HEIGHT = HEIGHT
HOLE_RADIUS = 1.27

# Measured partition bounds (mm) in the source sketch's lower-left-origin coordinates.
PARTITION_BOUNDS = [
    (9.18, 10.34, 2.54, 35.66),
    (19.47, 21.37, 10.72, 47.67),
    (28.76, 30.12, 2.04, 29.14),
    (21.37, 35.04, 40.61, 42.34),
    (35.43, 48.00, 27.17, 28.69),
]
# Measured floor-hole centres (mm) in the same sketch coordinates.
HOLE_CENTRES = [
    (5.45, 6.23),
    (5.26, 10.71),
    (41.08, 6.23),
    (24.72, 45.36),
]

tray = s3d.box("Tray", SIDE, SIDE, HEIGHT)
s3d.pocket(tray, s3d.rect(SIDE - 2 * WALL, SIDE - 2 * WALL), depth=2 * WALL, on=tray.face("top"))
ribs = [s3d.at(s3d.box("Partition", xmax - xmin, ymax - ymin, RIB_HEIGHT), x=(xmin + xmax) / 2 - SIDE / 2, y=(ymin + ymax) / 2 - SIDE / 2) for xmin, xmax, ymin, ymax in PARTITION_BOUNDS]
s3d.join(tray, ribs)
s3d.hole(tray, 2 * HOLE_RADIUS, on=[(x - SIDE / 2, y - SIDE / 2) for x, y in HOLE_CENTRES])