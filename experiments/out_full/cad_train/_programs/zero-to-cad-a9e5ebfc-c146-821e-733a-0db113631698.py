import sand3d as s3d
import math

BRACE_WIDTH = 80.0
BRACE_DEPTH = 30.0
BRACE_HEIGHT = 40.0
WALL_THICKNESS = 4.0
RIB_WIDTH = 20.0
RIB_HEIGHT = 30.0
RIB_THICKNESS = 5.0
HOLE_DIAMETER = 5.0
HOLE_SPACING = 25.0
HOLE_OFFSET = 10.0
BEVEL_ANGLE = 30

bevel_distance = WALL_THICKNESS * math.tan(math.radians(BEVEL_ANGLE))
brace = s3d.box("Brace", BRACE_WIDTH, BRACE_DEPTH, BRACE_HEIGHT)
cavity = s3d.at(s3d.box("Cavity", BRACE_WIDTH - 2 * WALL_THICKNESS, BRACE_DEPTH - 2 * WALL_THICKNESS, BRACE_HEIGHT - WALL_THICKNESS + WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(brace, cavity)
rib_y = BRACE_DEPTH / 2 - WALL_THICKNESS - RIB_THICKNESS / 2
rib = s3d.at(s3d.box("Rib", RIB_WIDTH, RIB_THICKNESS, RIB_HEIGHT), y=rib_y, z=WALL_THICKNESS)
s3d.join(brace, rib)
s3d.hole(brace, HOLE_DIAMETER, on=s3d.grid(2, 1, HOLE_SPACING))
bevel = s3d.extrude("Top front bevel cutter", s3d.poly([(0, 0), (bevel_distance, 0), (0, bevel_distance)]), BRACE_WIDTH * 2)
bevel = s3d.at(bevel, x=0, y=-BRACE_DEPTH / 2, z=BRACE_HEIGHT - bevel_distance, ry=90)
s3d.cut(brace, bevel)