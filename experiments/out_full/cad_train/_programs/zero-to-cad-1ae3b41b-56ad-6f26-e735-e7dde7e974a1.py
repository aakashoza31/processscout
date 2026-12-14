import sand3d as s3d
OUTER_RADIUS = 30.0
HEIGHT = 60.0
INNER_WALL = 4.0
OUTER_WALL = 5.0
VENT_WIDTH = 20.0
VENT_HEIGHT = 8.0
CHAMFER_DIST = 1.0
HOLE_DIA = 4.0
HOLE_SPACING = 30.0
inner_radius = OUTER_RADIUS - INNER_WALL
shell_outer_radius = OUTER_RADIUS + OUTER_WALL
shell_inner_radius = inner_radius - OUTER_WALL
shell_height = HEIGHT + 2 * OUTER_WALL
slot_x = OUTER_RADIUS + OUTER_WALL / 2
cutter_depth = shell_height + 2 * INNER_WALL
body = s3d.tube("Body", shell_outer_radius * 2, shell_inner_radius * 2, shell_height)
slot = s3d.at(s3d.box("VentCutter", VENT_WIDTH, VENT_HEIGHT, cutter_depth), x=slot_x, z=cutter_depth / 2)
s3d.cut(body, slot)
s3d.chamfer(body, CHAMFER_DIST, angle=30)