import sand3d as s3d
import math

LENGTH = 80.0
INNER_RADIUS = 20.0
WALL_THICKNESS = 5.0
ENTRY_ANGLE = 45.0
FILLET_RADIUS = 2.0
TAB_WIDTH = 10.0
TAB_HEIGHT = 20.0
TAB_DEPTH = 8.0
HOLE_DIA = 4.0
HOLE_SPACING = 12.0

entry_len = WALL_THICKNESS / math.tan(math.radians(ENTRY_ANGLE))
outer_radius = INNER_RADIUS + WALL_THICKNESS
tab_center_x = outer_radius + TAB_DEPTH / 2
tab_center_z = LENGTH / 2

body = s3d.revolve("SocketBody", [(INNER_RADIUS, 0), (outer_radius, 0), (outer_radius, LENGTH - entry_len), (INNER_RADIUS, LENGTH)])
s3d.fillet(body, FILLET_RADIUS, edges="rim")
tab = s3d.at(s3d.box("MountTab", TAB_WIDTH, TAB_DEPTH, TAB_HEIGHT), x=tab_center_x, y=0, z=tab_center_z - TAB_HEIGHT / 2)
s3d.join(body, tab)
s3d.hole(body, HOLE_DIA, on=s3d.grid(1, 2, 0, HOLE_SPACING).move(x=tab_center_x, z=tab_center_z).turn(ry=90))