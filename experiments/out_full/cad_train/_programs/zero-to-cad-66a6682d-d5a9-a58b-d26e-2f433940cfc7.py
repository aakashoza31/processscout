import sand3d as s3d
import math

WIDTH = 80.0
DEPTH = 60.0
THICKNESS = 4.0
EDGE_CLEARANCE = 5.0
SLOT_WIDTH = 6.0
SLOT_SPACING = 12.0
SLOT_ANGLE = 45.0
CHAMFER = 0.5
HOLE_DIAMETER = 4.0
HOLE_CBORE_DIAMETER = 6.5
HOLE_CBORE_DEPTH = 2.5
HOLE_POS1 = 20.0
HOLE_POS2 = 60.0

plate = s3d.extrude("Plate", s3d.rect(WIDTH, DEPTH), THICKNESS)
s3d.chamfer(plate, CHAMFER, angle=45)
slot_length = math.hypot(WIDTH, DEPTH) * 0.9
slot_depth = 0.8 * THICKNESS
cutter_height = slot_depth + CHAMFER
cutter_z = THICKNESS - 0.5 * slot_depth + 0.5 * CHAMFER
slots = s3d.extrude("Slot cutter", s3d.rect(SLOT_WIDTH, slot_length), cutter_height)
slots = s3d.at(slots, rz=SLOT_ANGLE)
slots = s3d.at(slots, on=s3d.grid(5, 1, SLOT_SPACING).move(x=-11, z=cutter_z))
plate = s3d.cut(plate, slots)
hole_frames = [s3d.Frame((-HOLE_POS1, -0.5 * DEPTH + EDGE_CLEARANCE, THICKNESS)), s3d.Frame((HOLE_POS2-WIDTH, -0.5 * DEPTH + EDGE_CLEARANCE, THICKNESS))]
s3d.hole(plate, HOLE_DIAMETER, on=hole_frames, cbore=(HOLE_CBORE_DIAMETER, HOLE_CBORE_DEPTH))