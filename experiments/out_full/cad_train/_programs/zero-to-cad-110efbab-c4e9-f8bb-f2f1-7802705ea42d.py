import sand3d as s3d
import math

PLATE_LENGTH = 80.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 8.0
HEX_FLAT_TO_FLAT = 30.0

plate = s3d.extrude("plate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH), PLATE_THICKNESS)
hex_diameter = HEX_FLAT_TO_FLAT / math.sqrt(3) / 2
hex_cutter = s3d.extrude("hexagonal_cutter", s3d.polygon(6, hex_diameter), PLATE_THICKNESS)
s3d.cut(plate, hex_cutter)