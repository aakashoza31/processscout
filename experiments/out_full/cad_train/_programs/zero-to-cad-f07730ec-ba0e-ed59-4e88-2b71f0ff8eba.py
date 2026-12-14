import sand3d as s3d
import math

BASE_HEIGHT = 30.0
OUTER_RADIUS_BOTTOM = 40.0
OUTER_RADIUS_TOP = 30.0
WALL_THICKNESS = 5.0
INTERIOR_FILLET_RADIUS = 2.0
CHAMFER_SIZE = 1.0
HOLE_DIAMETER = 6.0
HOLE_COUNT = 6
HOLE_CIRCLE_RADIUS = 20.0
TAB_WIDTH = 10.0
TAB_LENGTH = 20.0
TAB_HEIGHT = 5.0
POCKET_DIAMETER = 30.0
POCKET_DEPTH = 3.0

outer_slope = (OUTER_RADIUS_BOTTOM - OUTER_RADIUS_TOP) / BASE_HEIGHT
outer_chamfer_z = CHAMFER_SIZE / math.sqrt(1.0 + outer_slope ** 2)
outer_chamfer_r = OUTER_RADIUS_BOTTOM - outer_slope * outer_chamfer_z
inner_radius_bottom = OUTER_RADIUS_BOTTOM - WALL_THICKNESS
inner_radius_top = OUTER_RADIUS_TOP - WALL_THICKNESS
inner_slope = (inner_radius_bottom - inner_radius_top) / (BASE_HEIGHT - INTERIOR_FILLET_RADIUS)
inner_chamfer_z = CHAMFER_SIZE / math.sqrt(1.0 + inner_slope ** 2)
inner_chamfer_r = inner_radius_bottom - inner_slope * inner_chamfer_z

shell_profile = [
    (OUTER_RADIUS_BOTTOM - CHAMFER_SIZE, 0.0),
    (outer_chamfer_r, outer_chamfer_z),
    (OUTER_RADIUS_TOP, BASE_HEIGHT),
    (OUTER_RADIUS_TOP - WALL_THICKNESS - INTERIOR_FILLET_RADIUS, BASE_HEIGHT),
    (inner_radius_top, BASE_HEIGHT - INTERIOR_FILLET_RADIUS),
    (inner_radius_top - INTERIOR_FILLET_RADIUS, BASE_HEIGHT),
    (inner_chamfer_r, inner_chamfer_z),
    (inner_radius_bottom - CHAMFER_SIZE, 0.0),
]
shell = s3d.revolve("Shell", shell_profile)
tab = s3d.at(s3d.box("MountingTab", TAB_WIDTH, TAB_LENGTH, TAB_HEIGHT), x=OUTER_RADIUS_BOTTOM - TAB_WIDTH / 2.0)
s3d.join(shell, tab)