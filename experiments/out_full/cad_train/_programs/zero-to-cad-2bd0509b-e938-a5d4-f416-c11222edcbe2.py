import sand3d as s3d
import math

CAP_HEIGHT = 60.0
BASE_OUTER_DIA = 80.0
TOP_OUTER_DIA = 50.0
WALL_THICKNESS = 4.0
FILLET_RADIUS = 3.0
O_RING_GROOVE_DIA = 30.0
O_RING_GROOVE_DEPTH = 5.0
TAB_WIDTH = 10.0
TAB_LENGTH = 20.0
TAB_THICKNESS = 5.0
VENT_HOLE_DIA = 4.0
VENT_HOLE_COUNT = 6

base_radius = BASE_OUTER_DIA / 2
slope = (base_radius - TOP_OUTER_DIA / 2) / CAP_HEIGHT
offset = WALL_THICKNESS * math.sqrt(1 + slope ** 2)
inner_bottom_z = WALL_THICKNESS
inner_top_z = CAP_HEIGHT - WALL_THICKNESS
inner_bottom_dia = 2 * (base_radius - slope * inner_bottom_z - offset)
inner_top_dia = 2 * (base_radius - slope * inner_top_z - offset)

cap = s3d.at(s3d.cone("cap", BASE_OUTER_DIA, CAP_HEIGHT, d2=TOP_OUTER_DIA), z=5)
inner = s3d.at(s3d.cone("interior", inner_bottom_dia, inner_top_z-inner_bottom_z, d2=inner_top_dia), z=9)
s3d.cut(cap, inner)
s3d.fillet(cap, FILLET_RADIUS, edges="rim")
groove_height = O_RING_GROOVE_DEPTH + WALL_THICKNESS
groove = s3d.at(s3d.cylinder("groove cutter", O_RING_GROOVE_DIA, groove_height), z=CAP_HEIGHT-O_RING_GROOVE_DEPTH+5)
s3d.cut(cap, groove)
tab = s3d.at(s3d.box("bottom tab", TAB_WIDTH, TAB_LENGTH, TAB_THICKNESS), z=0)
s3d.join(cap, tab)
s3d.hole(cap, VENT_HOLE_DIA, depth=CAP_HEIGHT+TAB_THICKNESS+2*WALL_THICKNESS, on=s3d.ring(VENT_HOLE_COUNT, BASE_OUTER_DIA/2-WALL_THICKNESS-VENT_HOLE_DIA/2).move(z=5))