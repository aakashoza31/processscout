import sand3d as s3d

WIDTH = 40.0
THICKNESS = 5.0
CORNER_RADIUS = 6.0
END_RADIUS = 2.4
LENGTH = 85.0
HOLE_RADIUS = 7.0

profile = s3d.poly([
    (-WIDTH / 2, -WIDTH / 2),
    (-WIDTH / 2, WIDTH / 2),
    (-WIDTH / 2 + END_RADIUS, WIDTH / 2),
    s3d.arc(center=(-WIDTH / 2 + END_RADIUS, WIDTH / 2 - END_RADIUS), r=END_RADIUS, start=90, end=0),
    (-WIDTH / 2 + THICKNESS, -WIDTH / 2 + THICKNESS + CORNER_RADIUS),
    s3d.arc(center=(-WIDTH / 2 + THICKNESS + CORNER_RADIUS, -WIDTH / 2 + THICKNESS + CORNER_RADIUS), r=CORNER_RADIUS, start=180, end=270),
    (WIDTH / 2 - END_RADIUS, -WIDTH / 2 + THICKNESS),
    s3d.arc(center=(WIDTH / 2 - END_RADIUS, -WIDTH / 2 + END_RADIUS), r=END_RADIUS, start=90, end=0),
    (WIDTH / 2, -WIDTH / 2),
])
bracket = s3d.extrude("Bracket", profile, LENGTH)
s3d.hole(bracket, 2 * HOLE_RADIUS, on=[
    s3d.Frame((0, -WIDTH / 2 + THICKNESS / 2, 20), normal=(0, 1, 0), up=(0, 0, 1)),
    s3d.Frame((0, -WIDTH / 2 + THICKNESS / 2, 65), normal=(0, 1, 0), up=(0, 0, 1)),
])