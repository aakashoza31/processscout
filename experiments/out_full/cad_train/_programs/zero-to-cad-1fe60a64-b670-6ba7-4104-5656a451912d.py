import sand3d as s3d
import math

OUTER_DIAMETER = 40.0
LENGTH = 30.0
PERIPHERAL_FILLET = 2.0
HEX_FLAT_TO_FLAT = 10.0
HEX_DEPTH = 6.0
HEX_CHAMFER = 0.5
TAP_HOLE_DIAMETER = 4.0
TAP_HOLE_COUNTERBORE_DIA = 7.0
TAP_HOLE_COUNTERBORE_DEPTH = 2.0
TAP_HOLE_OFFSET = 12.0
SIDE_SLOT_WIDTH = 6.0
SIDE_SLOT_LENGTH = 12.0
SIDE_SLOT_DEPTH = 20.0

part = s3d.cylinder("Part", OUTER_DIAMETER, LENGTH)
s3d.fillet(part, PERIPHERAL_FILLET, edges="top bottom")
hex_profile = s3d.polygon(6, HEX_FLAT_TO_FLAT / math.cos(math.radians(30)))
s3d.pocket(part, hex_profile, depth=HEX_DEPTH, on=part.face("top"))
s3d.fillet(part, HEX_CHAMFER, edges="cut")
s3d.hole(part, TAP_HOLE_DIAMETER, on=[(-TAP_HOLE_OFFSET, 0), (TAP_HOLE_OFFSET, 0)], cbore=(TAP_HOLE_COUNTERBORE_DIA, TAP_HOLE_COUNTERBORE_DEPTH))
slot_tool = s3d.box("side slot tool", SIDE_SLOT_DEPTH, SIDE_SLOT_WIDTH, SIDE_SLOT_LENGTH)
slot_tool = s3d.at(slot_tool, x=OUTER_DIAMETER / 2 - SIDE_SLOT_DEPTH / 2, z=LENGTH / 2)
s3d.cut(part, slot_tool)