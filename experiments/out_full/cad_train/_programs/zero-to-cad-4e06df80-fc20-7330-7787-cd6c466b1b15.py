import sand3d as s3d
import math

OUTER_DIAMETER = 80.0
THICKNESS = 10.0
HEX_FLAT_TO_FLAT = 30.0
NUM_TRI_SLOTS = 6
TRI_SIDE = 12.0
TRI_OFFSET_FROM_EDGE = 8.0
CHAMFER_SIZE = 1.0
BOLT_HOLE_DIAMETER = 5.0
BOLT_HOLE_SPACING = 40.0

hex_radius = HEX_FLAT_TO_FLAT / (3**0.5)
tri_radius = TRI_SIDE / (3**0.5)
slot_center_radius = OUTER_DIAMETER / 2 - TRI_OFFSET_FROM_EDGE - TRI_SIDE / 2
hex_tool = s3d.extrude("Hex opening tool", s3d.polygon(6, hex_radius), 3 * THICKNESS)
plate = s3d.cylinder("Plate", OUTER_DIAMETER, THICKNESS)
s3d.cut(plate, s3d.at(hex_tool, z=-THICKNESS))
tri_tool = s3d.extrude("Triangle vent tool", s3d.polygon(3, tri_radius), 3 * THICKNESS)
s3d.cut(plate, s3d.at(tri_tool, on=s3d.ring(NUM_TRI_SLOTS, slot_center_radius), z=-THICKNESS))
s3d.chamfer(plate, CHAMFER_SIZE, edges="cut")
s3d.hole(plate, BOLT_HOLE_DIAMETER, on=[(-BOLT_HOLE_SPACING / 2, 0), (BOLT_HOLE_SPACING / 2, 0)])