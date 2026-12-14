import sand3d as s3d

PLATE_WIDTH = 80.0
PLATE_DEPTH = 60.0
PLATE_THICKNESS = 5.0
FILLET_RADIUS = 8.0
CHAMFER_SIZE = 0.5
HOLE_DIAMETER = 8.0
HOLE_PITCH_X = 20.0
HOLE_PITCH_Y = 20.0
SLOT_LENGTH = 72.0
SLOT_WIDTH = 8.0

plate = s3d.extrude("Plate", s3d.rect(PLATE_WIDTH, PLATE_DEPTH, r=FILLET_RADIUS), PLATE_THICKNESS)
s3d.hole(plate, HOLE_DIAMETER, on=[s3d.Frame((-20, -20, 0)), s3d.Frame((0, -20, 0)), s3d.Frame((20, -20, 0)), s3d.Frame((-10, 0, 0)), s3d.Frame((10, 0, 0)), s3d.Frame((30, 0, 0)), s3d.Frame((-20, 20, 0)), s3d.Frame((0, 20, 0)), s3d.Frame((20, 20, 0))])
slot = s3d.at(s3d.extrude("Slot cutter", s3d.rect(SLOT_LENGTH, SLOT_WIDTH), PLATE_THICKNESS + 2 * CHAMFER_SIZE), z=-CHAMFER_SIZE, rz=45)
s3d.cut(plate, slot)
s3d.chamfer(plate, CHAMFER_SIZE, angle=30)
