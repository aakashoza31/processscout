import sand3d as s3d
import math

BORE_DIAMETER = 28.0
OUTER_DIAMETER = 58.0
SHEET_THICKNESS = 5.0
CHAMFER_DISTANCE = 0.2
RADIAL_SLOT_WIDTH = 2.0
RADIAL_SLOT_COUNT = 4

plate = s3d.cylinder("Annular plate", OUTER_DIAMETER, SHEET_THICKNESS)
s3d.hole(plate, BORE_DIAMETER)
slot_radius = (OUTER_DIAMETER / 2 + BORE_DIAMETER / 2) / 2
slot_length = OUTER_DIAMETER / 2 - BORE_DIAMETER / 2
slot = s3d.extrude("Radial slot", s3d.rect(RADIAL_SLOT_WIDTH, slot_length), SHEET_THICKNESS / 2 + CHAMFER_DISTANCE)
slots = s3d.at(slot, on=s3d.ring(RADIAL_SLOT_COUNT, slot_radius), z=SHEET_THICKNESS - (SHEET_THICKNESS / 2 + CHAMFER_DISTANCE) / 2)
s3d.cut(plate, slots)
s3d.chamfer(plate, CHAMFER_DISTANCE, angle=30)