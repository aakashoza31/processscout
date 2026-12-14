import sand3d as s3d
import math

PLATE_LENGTH = 80.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 8.0
CORNER_FILLET_RADIUS = 5.0
HEX_HOLE_FLAT_TO_FLAT = 30.0
MOUNTING_HOLE_DIAMETER = 6.0
MOUNTING_HOLE_OFFSET = 15.0
RIB_THICKNESS = 4.0
RIB_WIDTH = 12.0
RIB_LENGTH = PLATE_LENGTH - 2 * MOUNTING_HOLE_OFFSET

plate = s3d.extrude("Plate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH, r=CORNER_FILLET_RADIUS), PLATE_THICKNESS)
hex_diameter = HEX_HOLE_FLAT_TO_FLAT / math.cos(math.radians(30)) / 2
s3d.cut(plate, s3d.extrude("Hex cutter", s3d.polygon(6, hex_diameter), PLATE_THICKNESS + 2 * RIB_THICKNESS, on=s3d.Frame((0, 0, -RIB_THICKNESS))))
s3d.hole(plate, MOUNTING_HOLE_DIAMETER, on=s3d.grid(2, 2, 2 * MOUNTING_HOLE_OFFSET, 2 * MOUNTING_HOLE_OFFSET))
rib_z = PLATE_THICKNESS / 2 + RIB_THICKNESS / 2
rib = s3d.at(s3d.box("Rib", RIB_WIDTH, RIB_LENGTH, RIB_THICKNESS), z=rib_z)
rib_cross = s3d.at(s3d.box("Cross rib", RIB_WIDTH, RIB_LENGTH, RIB_THICKNESS), z=rib_z, rz=90)
s3d.join(plate, rib, rib_cross)
