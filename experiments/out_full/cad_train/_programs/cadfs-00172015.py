import sand3d as s3d

THICKNESS = 3.0
END_RADIUS = 4.0
STRAIGHT_LENGTH = 39.4
HOLE_RADIUS = 1.5
ENGRAVING_DEPTH = 0.5

plate = s3d.at(s3d.extrude("CapsulePlate", s3d.slot(STRAIGHT_LENGTH + 2 * END_RADIUS, 2 * END_RADIUS), THICKNESS), rz=90)
s3d.hole(plate, 2 * HOLE_RADIUS, on=[(0, -STRAIGHT_LENGTH / 2), (0, STRAIGHT_LENGTH / 2)])