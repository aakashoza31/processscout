import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 40.0
PLATE_THICKNESS = 6.0
ARC_RADIUS = 15.0
SLOT_LENGTH = 20.0
SLOT_WIDTH = 5.0
SLOT_SPACING = 10.0
NUM_SLOTS = 3
CHAMFER_DISTANCE = 2.0
HOLE_DIAMETER = 4.0
HOLE_OFFSET = 5.0

plate = s3d.extrude("Plate", s3d.poly([(-PLATE_LENGTH / 2, -PLATE_WIDTH / 2), s3d.arc(center=(PLATE_LENGTH / 2 - ARC_RADIUS, 0), r=ARC_RADIUS, start=-90, end=90), (-PLATE_LENGTH / 2, PLATE_WIDTH / 2)]), PLATE_THICKNESS)
slots = s3d.extrude("Slot cutter", s3d.rect(SLOT_LENGTH, SLOT_WIDTH), PLATE_THICKNESS + 2 * CHAMFER_DISTANCE)
slots = s3d.at(slots, on=[s3d.Frame((-PLATE_LENGTH / 2 + 2.5, 0, -CHAMFER_DISTANCE)), s3d.Frame((-PLATE_LENGTH / 2 + 32.5, 0, -CHAMFER_DISTANCE)), s3d.Frame((-PLATE_LENGTH / 2 + 62.5, 0, -CHAMFER_DISTANCE))])
plate = s3d.cut(plate, slots)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(2, 2, PLATE_LENGTH - 2 * HOLE_OFFSET, PLATE_WIDTH - 2 * HOLE_OFFSET))
plate = s3d.chamfer(plate, CHAMFER_DISTANCE, angle=30)