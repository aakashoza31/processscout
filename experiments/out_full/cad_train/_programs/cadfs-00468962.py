import sand3d as s3d

WIDTH = 15.0
HEIGHT = 25.0
DEPTH = 7.0
CORNER_RADIUS = 5.0
CORNER_CENTER_X = WIDTH - CORNER_RADIUS
CORNER_CENTER_Y = -CORNER_RADIUS
HOLE_LENGTH = 20.0

profile = s3d.poly([
    (0, 0),
    (CORNER_CENTER_X, 0),
    s3d.arc(center=(CORNER_CENTER_X, CORNER_CENTER_Y), r=CORNER_RADIUS, start=90, end=0),
    (WIDTH, -HEIGHT),
    (0, -HEIGHT),
])
part = s3d.extrude("Part", profile, DEPTH)

# Measured side-face hole centres (z, y) and radii, in millimetres.
HOLES = [
    (2.99, -12.24, 1.50),
    (3.00, -16.00, 1.50),
    (3.65, -21.59, 2.50),
]
for z, y, radius in HOLES:
    s3d.hole(part, radius * 2, on=s3d.Frame((0, y, z), normal=(1, 0, 0)))

s3d.transform(part, x=-WIDTH / 2, y=HEIGHT / 2)