import sand3d as s3d

OUTER_DIAMETER = 80.0
HEIGHT = 30.0
WALL_THICKNESS = 2.0
INNER_FILLET_RADIUS = 1.0
TAB_WIDTH = 8.0
TAB_HEIGHT = 12.0
TAB_THICKNESS = 2.0
TAB_OFFSET = 5.0
MOUNT_HOLE_DIAMETER = 4.0
MOUNT_HOLE_COUNT = 6
MOUNT_HOLE_SETBACK = 3.0

outer_radius = OUTER_DIAMETER / 2
inner_radius = outer_radius - WALL_THICKNESS
cavity_height = HEIGHT - 2 * WALL_THICKNESS
hole_pattern_radius = OUTER_DIAMETER / 2 - WALL_THICKNESS / 2 - MOUNT_HOLE_SETBACK

body = s3d.cylinder("Socket", OUTER_DIAMETER, HEIGHT)
cavity = s3d.at(s3d.cylinder("Cavity", 2 * inner_radius, cavity_height), z=WALL_THICKNESS)
s3d.cut(body, cavity)
s3d.fillet(body, INNER_FILLET_RADIUS, edges="all")

tab = s3d.box("Mounting tab", TAB_WIDTH, TAB_HEIGHT, TAB_THICKNESS)
tab = s3d.at(tab, y=-TAB_HEIGHT / 2, z=TAB_OFFSET - TAB_THICKNESS / 2)
tabs = s3d.at(tab, on=s3d.ring(4, outer_radius + WALL_THICKNESS / 2))
s3d.join(body, tabs)
s3d.hole(body, MOUNT_HOLE_DIAMETER, depth=HEIGHT, on=s3d.ring(MOUNT_HOLE_COUNT, hole_pattern_radius))