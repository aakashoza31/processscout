import sand3d as s3d

R_CIRCLE = 30.0
OVAL_WIDTH = 50.0
OVAL_HEIGHT = 40.0
SHELL_HEIGHT = 60.0
WALL_THICKNESS = 3.0
FILLET_RADIUS = 2.0
OPEN_RADIUS = 28.0
MOUNT_HOLE_DIA = 5.0
MOUNT_HOLE_SPACING = 40.0
TAB_LENGTH = 20.0
TAB_WIDTH = 10.0
TAB_THICKNESS = 4.0

outer = s3d.loft("Shell", s3d.ellipse(R_CIRCLE * 2, R_CIRCLE * 2), s3d.at(s3d.ellipse(OVAL_WIDTH, OVAL_HEIGHT), z=SHELL_HEIGHT))
inner = s3d.loft("Interior", s3d.at(s3d.ellipse((R_CIRCLE - WALL_THICKNESS) * 2, (R_CIRCLE - WALL_THICKNESS) * 2), z=WALL_THICKNESS), s3d.at(s3d.ellipse(OVAL_WIDTH - 2 * WALL_THICKNESS, OVAL_HEIGHT - 2 * WALL_THICKNESS), z=SHELL_HEIGHT - WALL_THICKNESS))
s3d.cut(outer, inner)
s3d.hole(outer, OPEN_RADIUS * 2, on=outer.face("start"), depth=WALL_THICKNESS)
s3d.hole(outer, MOUNT_HOLE_DIA, on=s3d.grid(2, 1, MOUNT_HOLE_SPACING, on=outer.face("end")), depth=SHELL_HEIGHT)
tab = s3d.at(s3d.box("Latch tab", TAB_LENGTH, TAB_WIDTH, TAB_THICKNESS), z=SHELL_HEIGHT)
s3d.join(outer, tab)