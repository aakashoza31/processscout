import sand3d as s3d

CHANNEL_LENGTH = 80.0
CHANNEL_HEIGHT = 30.0
CHANNEL_DEPTH = 20.0
WALL_THICKNESS = 1.0
TAB_HEIGHT = 15.0
TAB_THICKNESS = 2.0
SCREW_HOLE_DIAMETER = 3.0
SCREW_HOLE_SPACING = CHANNEL_HEIGHT / 3.0
CHAMFER_SIZE = 0.3

channel = s3d.box("channel", CHANNEL_LENGTH, CHANNEL_HEIGHT, CHANNEL_DEPTH)
cavity_length = CHANNEL_LENGTH - 2 * WALL_THICKNESS
cavity_height = CHANNEL_HEIGHT - WALL_THICKNESS + WALL_THICKNESS
cavity_depth = CHANNEL_DEPTH - WALL_THICKNESS + WALL_THICKNESS
cavity = s3d.at(s3d.box("cavity", cavity_length, cavity_height, cavity_depth), y=WALL_THICKNESS + cavity_height / 2 - CHANNEL_HEIGHT / 2, z=WALL_THICKNESS + cavity_depth / 2 - CHANNEL_DEPTH / 2)
s3d.cut(channel, cavity)
s3d.hole(channel, SCREW_HOLE_DIAMETER, depth=CHANNEL_LENGTH + 2 * WALL_THICKNESS, on=s3d.grid(1, 2, 0, SCREW_HOLE_SPACING).turn(ry=90).move(y=-CHANNEL_HEIGHT/2, z=0))
tab = s3d.box("tab", TAB_THICKNESS, TAB_HEIGHT, CHANNEL_DEPTH)
negative_tab = s3d.at(s3d.copy(tab), x=-CHANNEL_LENGTH/2-TAB_THICKNESS/2, y=0)
positive_tab = s3d.at(tab, x=CHANNEL_LENGTH/2+TAB_THICKNESS/2, y=0)
s3d.join(channel, negative_tab, positive_tab)
s3d.chamfer(channel, CHAMFER_SIZE, angle=30)