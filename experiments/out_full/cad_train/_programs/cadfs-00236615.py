import sand3d as s3d

WIDTH = 21.63
LENGTH = 44.98
THICKNESS = 15.0
UPPER_HOLE_Y = 12.04
UPPER_HOLE_DIAMETER = 3.4544
CENTER_HOLE_DIAMETER = 1.0
POCKET_Y = -12.5
POCKET_RADIUS = 4.25
POCKET_DEPTH = 3.2

body = s3d.box("Part", WIDTH, LENGTH, THICKNESS)
s3d.at(body, z=0)
s3d.hole(body, UPPER_HOLE_DIAMETER, on=(0, UPPER_HOLE_Y))
s3d.hole(body, CENTER_HOLE_DIAMETER)
pocket_profile = s3d.polygon(6, 2 * POCKET_RADIUS)
s3d.pocket(body, pocket_profile, depth=POCKET_DEPTH, on=s3d.Frame((0, POCKET_Y, THICKNESS)))