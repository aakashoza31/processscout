import sand3d as s3d
import math

BASE_DIAMETER = 80.0
NECK_TOP_DIAMETER = 30.0
COVER_HEIGHT = 30.0
SHELL_THICKNESS = 2.5
BOLT_HOLE_DIAMETER = 8.0
CHAMFER_SIZE = 1.0
NOTCH_WIDTH = 12.0
NOTCH_HEIGHT = 6.0
BOTTOM_TAB_WIDTH = 20.0
BOTTOM_TAB_HEIGHT = 10.0
BOTTOM_TAB_DEPTH = 5.0

base_radius = BASE_DIAMETER / 2
neck_radius = NECK_TOP_DIAMETER / 2
slope = (base_radius - neck_radius) / COVER_HEIGHT
offset = SHELL_THICKNESS * math.sqrt(1 + slope ** 2)
body = s3d.revolve("Cover", [(0, 0), (base_radius, 0), (neck_radius + CHAMFER_SIZE, COVER_HEIGHT), (0, COVER_HEIGHT)])
inner_bottom_radius = base_radius - slope * SHELL_THICKNESS - offset
inner_top_z = COVER_HEIGHT - SHELL_THICKNESS
inner_top_radius = base_radius - slope * inner_top_z - offset
cavity = s3d.revolve("Cavity", [(0, SHELL_THICKNESS), (inner_bottom_radius, SHELL_THICKNESS), (inner_top_radius, inner_top_z), (0, inner_top_z)])
s3d.cut(body, cavity)
hole = s3d.revolve("Bolt hole cutter", [(0, inner_top_z - 2*SHELL_THICKNESS), (BOLT_HOLE_DIAMETER/2, inner_top_z - 2*SHELL_THICKNESS), (BOLT_HOLE_DIAMETER/2, COVER_HEIGHT-CHAMFER_SIZE), (BOLT_HOLE_DIAMETER/2+CHAMFER_SIZE, COVER_HEIGHT), (BOLT_HOLE_DIAMETER/2+CHAMFER_SIZE, COVER_HEIGHT+2*SHELL_THICKNESS), (0, COVER_HEIGHT+2*SHELL_THICKNESS)])
s3d.cut(body, hole)
tab = s3d.box("Bottom tab cutter", BOTTOM_TAB_WIDTH, BOTTOM_TAB_HEIGHT, BOTTOM_TAB_DEPTH+2*SHELL_THICKNESS)
tab = s3d.at(tab, z=-2*SHELL_THICKNESS)
s3d.cut(body, tab)