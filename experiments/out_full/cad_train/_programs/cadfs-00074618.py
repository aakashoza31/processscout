import sand3d as s3d

WIDTH = 25.4
HEIGHT = 9.525
EXTRUSION_DEPTH = 152.4
GROOVE_RADIUS = 1.5875
GROOVE_SPACING = 3.97
# The source's groove centre positions, measured from the left edge.
GROOVE_CENTERS = (5.56, 12.7, 19.84)

profile = s3d.poly([
    (-WIDTH / 2, 0),
    (WIDTH / 2, 0),
    (WIDTH / 2, HEIGHT),
    (GROOVE_CENTERS[2] + GROOVE_RADIUS - WIDTH / 2, HEIGHT),
    s3d.arc(center=(GROOVE_CENTERS[2] - WIDTH / 2, HEIGHT), r=GROOVE_RADIUS, start=0, end=-180),
    (GROOVE_CENTERS[1] + GROOVE_RADIUS - WIDTH / 2, HEIGHT),
    s3d.arc(center=(GROOVE_CENTERS[1] - WIDTH / 2, HEIGHT), r=GROOVE_RADIUS, start=0, end=-180),
    (GROOVE_CENTERS[0] + GROOVE_RADIUS - WIDTH / 2, HEIGHT),
    s3d.arc(center=(GROOVE_CENTERS[0] - WIDTH / 2, HEIGHT), r=GROOVE_RADIUS, start=0, end=-180),
    (-WIDTH / 2, HEIGHT),
])
part = s3d.extrude("ExtrudedGroovedProfile", profile, EXTRUSION_DEPTH)
s3d.transform(part, rx=90, y=EXTRUSION_DEPTH / 2)