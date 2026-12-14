import sand3d as s3d
import math
BRACKET_LENGTH = 80.0
BRACKET_WIDTH = 40.0
BRACKET_THICKNESS = 8.0
RIB_THICKNESS = 4.0
RIB_HEIGHT = 6.0
RIB_RADIUS = 2.0
RIB_OFFSET = 10.0
HOLE_DIAMETER = 6.0
COUNTERSINK_DIAMETER = 10.0
COUNTERSINK_ANGLE = 82.0
HOLE_SPACING = BRACKET_LENGTH / 2.0
EDGE_CLEARANCE = 8.0
CHAMFER_DIST = 1.0
base = s3d.box("Bracket", BRACKET_LENGTH, BRACKET_WIDTH, BRACKET_THICKNESS)
central_rib = s3d.at(s3d.box("Central Rib", BRACKET_WIDTH * 0.6, RIB_THICKNESS, RIB_HEIGHT), z=BRACKET_THICKNESS)
left_rib = s3d.at(s3d.box("Side Rib", RIB_THICKNESS, BRACKET_WIDTH * 0.4, RIB_HEIGHT), x=-BRACKET_LENGTH / 2 + RIB_OFFSET, z=BRACKET_THICKNESS)
right_rib = s3d.at(s3d.copy(left_rib), x=BRACKET_LENGTH / 2 - RIB_OFFSET)
s3d.join(base, central_rib, left_rib, right_rib)
pocket = s3d.at(s3d.box("Bottom Pocket", BRACKET_LENGTH * 0.8, BRACKET_WIDTH * 0.6, BRACKET_THICKNESS * 0.5 + CHAMFER_DIST * 2), z=0)
s3d.cut(base, pocket)
side = s3d.Frame((0, BRACKET_WIDTH / 2, BRACKET_THICKNESS / 2), normal=(0, -1, 0), up=(0, 0, 1))
hole_frames = s3d.grid(2, 1, HOLE_SPACING, on=side)
s3d.hole(base, HOLE_DIAMETER, on=hole_frames, depth=BRACKET_THICKNESS + CHAMFER_DIST * 2, csk=(COUNTERSINK_DIAMETER, COUNTERSINK_ANGLE))
s3d.chamfer(base, CHAMFER_DIST, angle=1)
