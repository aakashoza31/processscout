import sand3d as s3d
import math
OUTER_DIAMETER = 80
INNER_DIAMETER = 40
COLLAR_HEIGHT = 20
HOLE_DIAMETER = 6
EDGE_FILLET_RADIUS = 2
TOP_CHAMFER = 1.5
TAB_WIDTH = 15
TAB_HEIGHT = 10
TAB_THICKNESS = 5
KEY_SLOT_WIDTH = 8
KEY_SLOT_LENGTH = 30
HOLE_SPACING = 12
ROWS = 5
COLS = 5
outer_radius = OUTER_DIAMETER / 2
inner_radius = INNER_DIAMETER / 2
chamfer_start_z = COLLAR_HEIGHT - TOP_CHAMFER
collar = s3d.revolve("Collar", [(outer_radius, 0), (outer_radius, chamfer_start_z), (outer_radius - TOP_CHAMFER, COLLAR_HEIGHT), (inner_radius + TOP_CHAMFER, COLLAR_HEIGHT), (inner_radius, chamfer_start_z), (inner_radius, 0)])
tab = s3d.at(s3d.box("Tab", TAB_WIDTH, TAB_HEIGHT, TAB_THICKNESS), x=outer_radius)
s3d.join(collar, tab)
s3d.hole(collar, HOLE_DIAMETER, on=s3d.grid(2, 2, 48, 48))
s3d.transform(collar, x=-3.75)