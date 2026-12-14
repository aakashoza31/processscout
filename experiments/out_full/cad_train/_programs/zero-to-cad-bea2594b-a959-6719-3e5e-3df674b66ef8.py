import sand3d as s3d

OUTER_DIAMETER = 90.0
THICKNESS = 5.0
BEVEL_DISTANCE = 0.5
HOLE_HEX_RADIUS = 4.0
HOLE_CENTER_RADIUS = OUTER_DIAMETER / 2 - 12.0
NUM_HOLES = 12
CENTRAL_HOLE_DIA = 8.0
CENTRAL_HOLE_DEPTH = THICKNESS
RIB_WIDTH = 5.0
RIB_LENGTH = OUTER_DIAMETER * 0.6
RIB_HEIGHT = 1.0
RIB_OFFSET = 2.0

base = s3d.cylinder("base", OUTER_DIAMETER, THICKNESS)
boss = s3d.at(s3d.cylinder("top_boss", CENTRAL_HOLE_DIA + 8, RIB_HEIGHT), z=THICKNESS)
s3d.join(base, boss)
rib = s3d.at(s3d.box("bottom_rib", RIB_LENGTH, RIB_WIDTH, RIB_HEIGHT), z=-RIB_HEIGHT)
s3d.join(base, rib)
s3d.hole(base, CENTRAL_HOLE_DIA, depth=CENTRAL_HOLE_DEPTH, on=(0, 0, -RIB_HEIGHT))
hex_tool = s3d.at(s3d.extrude("hex_cutter", s3d.polygon(6, HOLE_HEX_RADIUS * 2), THICKNESS + BEVEL_DISTANCE / 5), z=-BEVEL_DISTANCE / 10, rz=30)
s3d.cut(base, s3d.at(hex_tool, on=s3d.ring(NUM_HOLES, HOLE_CENTER_RADIUS)))