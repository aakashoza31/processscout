import sand3d as s3d

PLATE_WIDTH = 20.0
PLATE_BOTTOM = -25.0
BOSS_CENTER_Y = 15.0
BOSS_RADIUS = 10.0
PLATE_DEPTH = 20.0
UPPER_HOLE_DIAMETER = 8.0
LOWER_HOLE_DIAMETER = 8.0
CROSS_HOLE_DIAMETER = 8.16
CROSS_HOLE_LENGTH = 20.0

profile = s3d.poly([
    (-PLATE_WIDTH / 2, PLATE_BOTTOM),
    (PLATE_WIDTH / 2, PLATE_BOTTOM),
    (PLATE_WIDTH / 2, BOSS_CENTER_Y),
    s3d.arc(center=(0, BOSS_CENTER_Y), r=BOSS_RADIUS, start=0, end=180),
])
part = s3d.extrude("ParametricPlate", profile, PLATE_DEPTH)
s3d.hole(part, UPPER_HOLE_DIAMETER, on=(0, BOSS_CENTER_Y), depth=PLATE_DEPTH)
s3d.hole(part, LOWER_HOLE_DIAMETER, on=(0, -10.0), depth=PLATE_DEPTH)
cross_frame = s3d.Frame((0, PLATE_BOTTOM, PLATE_DEPTH / 2), normal=(0, 1, 0), up=(0, 0, 1))
s3d.hole(part, CROSS_HOLE_DIAMETER, on=cross_frame, depth=CROSS_HOLE_LENGTH)