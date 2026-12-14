import sand3d as s3d

EXTRUSION_DEPTH = 24.0
LEFT_X = -16.71
INNER_X = -1.71
RIGHT_X = 9.92
TOP_Y = 1.71
BOTTOM_INNER_Y = -11.58
BOTTOM_Y = -13.29
CORNER_RADIUS = 1.98
LARGE_CORNER_RADIUS = 3.69
HOLE_RADIUS = 1.8288
HOLE_X = 5.95
HOLE_Z_POSITIONS = (3.97, 20.03)

x_center = (LEFT_X + RIGHT_X) / 2.0
y_center = (BOTTOM_Y + TOP_Y) / 2.0
profile = s3d.poly([(0.0-x_center, 0.0-y_center), (0.0-x_center, BOTTOM_Y-y_center), (LEFT_X-x_center, BOTTOM_Y-y_center), (LEFT_X-x_center, BOTTOM_INNER_Y-y_center), (INNER_X-x_center, BOTTOM_INNER_Y-y_center), (INNER_X-x_center, TOP_Y-y_center), (RIGHT_X-x_center, TOP_Y-y_center), (RIGHT_X-x_center, 0.0-y_center)])
body = s3d.extrude("Bracket", profile, EXTRUSION_DEPTH)
s3d.fillet(body, CORNER_RADIUS, edges="side")
s3d.hole(body, HOLE_RADIUS * 2, depth=TOP_Y + 4.0, on=[s3d.Frame((HOLE_X-x_center, 0.0-y_center, z), normal=(0, 1, 0)) for z in HOLE_Z_POSITIONS])