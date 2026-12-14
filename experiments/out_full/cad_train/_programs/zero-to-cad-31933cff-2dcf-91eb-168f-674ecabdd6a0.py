import sand3d as s3d
import math

OUTER_DIA = 80.0
INNER_DIA = 30.0
PLATE_THICKNESS = 8.0
CHAMFER_SIZE = 1.0
DOME_RADIUS = 12.0
DOME_DEPTH = 5.0
SLOT_WIDTH = 6.0
SLOT_LENGTH = 30.0
SLOT_RADIUS = 20.0
RIB_THICKNESS = 2.0
RIB_WIDTH = INNER_DIA / 2 - 2.0
CUTTER_DEPTH = PLATE_THICKNESS + 2 * CHAMFER_SIZE

plate = s3d.cylinder("Plate", OUTER_DIA, PLATE_THICKNESS)
s3d.hole(plate, INNER_DIA)
s3d.chamfer(plate, CHAMFER_SIZE, edges=["top", "bottom", "hole.rim"], angle=30)

slots = s3d.extrude("slot cutter", s3d.rect(SLOT_LENGTH, SLOT_WIDTH), CUTTER_DEPTH)
slots = s3d.at(slots, z=-CHAMFER_SIZE)
frames = s3d.ring(4, SLOT_RADIUS).turn(rz=90)
slots = s3d.at(slots, on=frames)
s3d.cut(plate, slots)

rib = s3d.box("rib", RIB_WIDTH, RIB_THICKNESS, PLATE_THICKNESS)
rib = s3d.at(rib, x=INNER_DIA / 2 - RIB_WIDTH / 2)
s3d.join(plate, rib)