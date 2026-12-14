import sand3d as s3d

HALF_WIDTH = 12.94
LOWER_ARC_MID_Y = -10.09
STRAIGHT_SIDE_HEIGHT = 27.98
UPPER_ARC_MID_Y = 40.92
THICKNESS = 2.0
HOLE_DIAMETER = 12.7

profile = s3d.poly([
    (-HALF_WIDTH, 0),
    s3d.arc(through=(0, LOWER_ARC_MID_Y), to=(HALF_WIDTH, 0)),
    (HALF_WIDTH, STRAIGHT_SIDE_HEIGHT),
    s3d.arc(through=(0, UPPER_ARC_MID_Y), to=(-HALF_WIDTH, STRAIGHT_SIDE_HEIGHT)),
])
plate = s3d.extrude("Plate", profile, THICKNESS, both=True)
plate = s3d.at(plate, z=THICKNESS / 2)
s3d.hole(plate, HOLE_DIAMETER, on=(0, STRAIGHT_SIDE_HEIGHT))