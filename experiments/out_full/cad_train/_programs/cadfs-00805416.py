import sand3d as s3d

LENGTH = 40.0
WIDTH = 10.0
HEIGHT = 7.0
NOTCH_RADIUS = 3.175
HOLE_RADIUS = 1.5
HOLE_SPACING = 12.0

profile = s3d.poly([(-LENGTH / 2, 0), (LENGTH / 2, 0), (LENGTH / 2, HEIGHT), (NOTCH_RADIUS, HEIGHT), s3d.arc(center=(0, HEIGHT), r=NOTCH_RADIUS, start=0, end=-180), (-LENGTH / 2, HEIGHT)])
body = s3d.extrude("ParametricBracket", profile, WIDTH)
s3d.at(body, y=-HEIGHT / 2)
s3d.hole(body, HOLE_RADIUS * 2, on=s3d.grid(2, 1, 2 * HOLE_SPACING, on=s3d.Frame((0, 0, WIDTH / 2), normal=(0, 1, 0), up=(0, 0, 1))))