import sand3d as s3d
import math

KNOB_HEIGHT = 60.0
KNOB_WIDTH = 30.0
WALL_THICKNESS = 1.0
SHELL_THICKNESS = 3.0
RIB_HEIGHT = 40.0
RIB_WIDTH = 5.0
RIB_THICKNESS = 2.5
KEYWAY_WIDTH = 5.0
KEYWAY_DEPTH = 2.0
BASE_FILLET_RADIUS = 2.0
EDGE_CHAMFER = 0.5

outer = s3d.box("outer_body", KNOB_WIDTH, SHELL_THICKNESS, KNOB_HEIGHT)
s3d.chamfer(outer, EDGE_CHAMFER, angle=math.degrees(0.5))
inner = s3d.at(s3d.box("inner_cavity", KNOB_WIDTH - 2 * WALL_THICKNESS, SHELL_THICKNESS - 2 * WALL_THICKNESS, KNOB_HEIGHT - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(outer, inner)
rib = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_THICKNESS, RIB_HEIGHT), y=(SHELL_THICKNESS - RIB_THICKNESS) / 2, z=(KNOB_HEIGHT - RIB_HEIGHT) / 2)
s3d.join(outer, rib)
keyway = s3d.at(s3d.box("keyway", KEYWAY_DEPTH + WALL_THICKNESS, KEYWAY_WIDTH, KNOB_HEIGHT), x=KNOB_WIDTH / 2 - KEYWAY_DEPTH / 2)
s3d.cut(outer, keyway)
s3d.fillet(outer, BASE_FILLET_RADIUS, edges="all")
s3d.transform(outer, x=1.25)