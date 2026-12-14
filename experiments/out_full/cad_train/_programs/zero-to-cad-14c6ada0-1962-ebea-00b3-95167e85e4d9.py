import sand3d as s3d
import math

OUTER_DIAMETER = 60.0
CAP_THICKNESS = 20.0
HEX_FLAT_TO_FLAT = 10.0
HEX_DEPTH = 6.0
GROOVE_WIDTH = 3.0
GROOVE_DEPTH = 2.0
GROOVE_OFFSET_FROM_EDGE = 4.0
CHAMFER_SIZE = 1.0

cap = s3d.cylinder("Cap", OUTER_DIAMETER, CAP_THICKNESS)
hex_tool = s3d.extrude("hex socket cutter", s3d.polygon(6, HEX_FLAT_TO_FLAT / math.sqrt(3)), HEX_DEPTH + CHAMFER_SIZE)
hex_tool = s3d.at(hex_tool, z=CAP_THICKNESS - HEX_DEPTH, rz=30)
s3d.cut(cap, hex_tool)
groove_outer_radius = OUTER_DIAMETER / 2 - GROOVE_OFFSET_FROM_EDGE
groove_inner_radius = groove_outer_radius - GROOVE_WIDTH
groove = s3d.tube("Peripheral groove cutter", 2 * groove_outer_radius, 2 * groove_inner_radius, GROOVE_DEPTH + CHAMFER_SIZE)
groove = s3d.at(groove, z=CAP_THICKNESS - GROOVE_DEPTH)
s3d.cut(cap, groove)
s3d.chamfer(cap, CHAMFER_SIZE, angle=20)
