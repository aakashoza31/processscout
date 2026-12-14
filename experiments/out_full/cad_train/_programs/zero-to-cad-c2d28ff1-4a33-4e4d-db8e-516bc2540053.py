import sand3d as s3d
import math

FLANGE_DIAMETER = 80
FLANGE_THICKNESS = 10
RIB_HEIGHT = 4
RIB_WIDTH = 5
HEX_FLAT_TO_FLAT = 12
HEX_DEPTH = 8
HOLE_DIAMETER = 4
HOLE_DEPTH = 6
HOLE_PATTERN_RADIUS = 30
HOLE_COUNT = 5
CHAMFER_SIZE = 1

flange = s3d.cylinder("flange", FLANGE_DIAMETER, FLANGE_THICKNESS)
rib_outer = s3d.at(s3d.cylinder("rib outer", FLANGE_DIAMETER, RIB_HEIGHT), z=FLANGE_THICKNESS)
rib_inner = s3d.at(s3d.cylinder("rib inner", FLANGE_DIAMETER - 2 * RIB_WIDTH, RIB_HEIGHT), z=FLANGE_THICKNESS)
rib = s3d.cut(rib_outer, rib_inner)
s3d.join(flange, rib)
s3d.hole(flange, HOLE_DIAMETER, depth=HOLE_DEPTH, on=s3d.ring(HOLE_COUNT, HOLE_PATTERN_RADIUS).move(z=FLANGE_THICKNESS + RIB_HEIGHT))
hex_diameter = HEX_FLAT_TO_FLAT / math.cos(math.pi / 6)
hex_tool = s3d.extrude("hex recess cutter", s3d.polygon(6, hex_diameter), HEX_DEPTH, on=s3d.Frame((0, 0, FLANGE_THICKNESS + RIB_HEIGHT - HEX_DEPTH)).turn(rz=30))
s3d.cut(flange, hex_tool)