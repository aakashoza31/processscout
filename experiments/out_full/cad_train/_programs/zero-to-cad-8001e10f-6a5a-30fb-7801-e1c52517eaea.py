import sand3d as s3d
import math

PLATE_SIZE = 80.0
PLATE_THICKNESS = 12.0
CENTRAL_CYLINDER_DIAMETER = 30.0
RECESS_DEPTH = 6.0
SLOT_LENGTH = 40.0
SLOT_WIDTH = 6.0
MOUNTING_HOLE_DIAMETER = 6.0
CBORE_RADIUS = 5.0
CBORE_OUTER_RADIUS = 9.0
CBORE_DEPTH = 4.0
EDGE_FILLET_RADIUS = 3.0
TOP_CHAMFER = 1.0
MARGIN_FROM_EDGE = 12.0

plate = s3d.extrude("Plate", s3d.rect(PLATE_SIZE, PLATE_SIZE, r=EDGE_FILLET_RADIUS), PLATE_THICKNESS)
s3d.chamfer(plate, TOP_CHAMFER, edges="top")
s3d.pocket(plate, s3d.circle(CENTRAL_CYLINDER_DIAMETER), depth=RECESS_DEPTH, on=plate.face("top"))
s3d.pocket(plate, s3d.rect(SLOT_LENGTH, SLOT_WIDTH), depth=RECESS_DEPTH, on=plate.face("top"))
mounting_offset = PLATE_SIZE / 2 - MARGIN_FROM_EDGE
mounting_frames = s3d.ring(4, math.sqrt(2) * mounting_offset, start=45) + s3d.ring(4, mounting_offset)
s3d.hole(plate, MOUNTING_HOLE_DIAMETER / 2, on=mounting_frames, cbore=(CBORE_OUTER_RADIUS, CBORE_DEPTH))