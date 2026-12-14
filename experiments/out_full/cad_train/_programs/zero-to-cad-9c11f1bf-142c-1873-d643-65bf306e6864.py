import sand3d as s3d

WIDTH = 66.63
HEIGHT = 76.94
THICKNESS = 10
SLOT_LENGTH = 19
SLOT_WIDTH = 4

plate = s3d.extrude("triangular plate", s3d.polygon(3, HEIGHT), THICKNESS)
plate = s3d.at(plate, rz=-90)
plate = s3d.pocket(plate, s3d.slot(SLOT_LENGTH, SLOT_WIDTH), depth=THICKNESS, on=plate.face("top").turn(rz=30))