import sand3d as s3d
import math

OUTER_FLAT = 80
PLATE_THICKNESS = 8
EDGE_FILLET = 0.5
POCKET_DIAMETER = 30
POCKET_DEPTH = 4
SLOT_LENGTH = 20
SLOT_WIDTH = 5
HEX_DIAMETER = OUTER_FLAT / math.cos(math.pi / 6)
SLOT_OFFSET = (OUTER_FLAT / 2) - (SLOT_LENGTH / 2)
CUTTER_DEPTH = PLATE_THICKNESS * 2

plate = s3d.extrude("Plate", s3d.polygon(6, HEX_DIAMETER), PLATE_THICKNESS)
s3d.hole(plate, POCKET_DIAMETER, depth=POCKET_DEPTH, on=(0, 0, PLATE_THICKNESS))
slot = s3d.extrude("slot", s3d.rect(SLOT_WIDTH, SLOT_LENGTH), CUTTER_DEPTH)
slots = s3d.at(slot, on=s3d.ring(4, SLOT_OFFSET, start=90), z=-PLATE_THICKNESS / 2)
s3d.cut(plate, slots)
s3d.fillet(plate, EDGE_FILLET, edges="side")