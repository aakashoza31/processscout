import sand3d as s3d
import math

HEX_FLAT_WIDTH = 20.0
HEX_LENGTH = 70.0
SLOT_WIDTH = 5.0
SLOT_DEPTH = 10.0
SET_SCREW_DIAMETER = 4.0
COUNTERBORE_DIAMETER = 7.0
COUNTERBORE_DEPTH = 5.0
CHAMFER_SIZE = 0.5
RIB_THICKNESS = 2.0
RIB_WIDTH = 8.0
RIB_HEIGHT = 4.0

HEX_SIDE = HEX_FLAT_WIDTH / (2 * math.cos(math.radians(30)))
HEX_RADIUS = HEX_SIDE / 2
HEX_APOTHEM = HEX_RADIUS * math.cos(math.radians(30))

hex_frame = s3d.Frame().turn(rz=30)
part = s3d.extrude("Part", s3d.polygon(6, 2 * HEX_RADIUS), HEX_LENGTH, on=hex_frame)
s3d.chamfer(part, CHAMFER_SIZE, edges="side", angle=45)
slot_frame = s3d.Frame((HEX_APOTHEM / 2, -HEX_APOTHEM * math.cos(math.radians(30)), SLOT_DEPTH / 2))
slot_frame = slot_frame.turn(rz=30)
slot = s3d.at(s3d.box("slot", SLOT_WIDTH, SLOT_DEPTH, SLOT_DEPTH), on=slot_frame)
s3d.cut(part, slot)
cross_frame = s3d.Frame((-HEX_APOTHEM / 2, HEX_APOTHEM * math.cos(math.radians(30)), HEX_LENGTH / 2), ( -0.5, math.cos(math.radians(30)), 0))
s3d.hole(part, SET_SCREW_DIAMETER, on=cross_frame, depth=2 * HEX_RADIUS)
s3d.hole(part, COUNTERBORE_DIAMETER, on=(0, 0), depth=HEX_LENGTH - COUNTERBORE_DEPTH)
