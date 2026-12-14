import sand3d as s3d
import math

PLATE_LENGTH = 80.0
PLATE_WIDTH = 50.0
PLATE_THICKNESS = 8.0
CAVITY_SIZE = 30.0
SLOT_WIDTH = 10.0
SLOT_LENGTH = 25.0
HOLE_DIA = 5.0
COUNTERSINK_DIA = 9.0
COUNTERSINK_ANGLE = 90.0
HOLE_SPACING = 15.0
CHAMFER_SIZE = 1.0
RIB_HEIGHT = 3.0
RIB_THICKNESS = 5.0
RIB_SPACING = 20.0

plate = s3d.box("Plate", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS)
cavity = s3d.extrude("Cavity", s3d.rect(CAVITY_SIZE, CAVITY_SIZE), PLATE_THICKNESS)
s3d.cut(plate, cavity)
slots = s3d.extrude("Slots", s3d.rect(SLOT_WIDTH, SLOT_LENGTH), PLATE_THICKNESS)
slots = s3d.at(slots, on=s3d.grid(2, 1, PLATE_LENGTH / 2))
s3d.cut(plate, slots)
hole_frames = s3d.grid(5, 1, HOLE_SPACING).move(x=-PLATE_LENGTH / 2 + HOLE_SPACING)
s3d.hole(plate, HOLE_DIA, on=hole_frames, csk=(COUNTERSINK_DIA, COUNTERSINK_ANGLE))
ribs = s3d.extrude("Ribs", s3d.rect(RIB_THICKNESS, PLATE_WIDTH - 2 * CHAMFER_SIZE), RIB_HEIGHT)
ribs = s3d.at(ribs, on=s3d.grid(3, 1, RIB_SPACING), z=PLATE_THICKNESS)
s3d.join(plate, ribs)
s3d.chamfer(plate, CHAMFER_SIZE, angle=30)
