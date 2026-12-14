import sand3d as s3d

CHANNEL_LENGTH = 80.0
CHANNEL_WIDTH = 40.0
CHANNEL_HEIGHT = 30.0
WALL_THICKNESS = 1.5
TAB_THICKNESS = 2.0
TAB_WIDTH = 10.0
TAB_HEIGHT = 15.0
CHAMFER_SIZE = 0.5
HOLE_DIAMETER = 12.0

body = s3d.box("channel_body", CHANNEL_WIDTH, CHANNEL_HEIGHT, CHANNEL_LENGTH)
s3d.chamfer(body, CHAMFER_SIZE, edges="side", angle=10.0)
tab = s3d.box("tab", TAB_THICKNESS, TAB_WIDTH, TAB_HEIGHT)
right_tab = s3d.at(s3d.copy(tab), x=CHANNEL_WIDTH / 2 + TAB_THICKNESS / 2, z=CHANNEL_LENGTH / 2 - TAB_HEIGHT / 2)
left_tab = s3d.at(s3d.copy(tab), x=-(CHANNEL_WIDTH / 2 + TAB_THICKNESS / 2), z=CHANNEL_LENGTH / 2 - TAB_HEIGHT / 2)
s3d.join(body, right_tab, left_tab)
s3d.delete(tab)
cavity = s3d.at(s3d.box("internal_cavity", CHANNEL_WIDTH - 2 * WALL_THICKNESS, CHANNEL_HEIGHT - 2 * WALL_THICKNESS, CHANNEL_LENGTH - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(body, cavity)
s3d.hole(body, HOLE_DIAMETER, depth=CHANNEL_HEIGHT + 2 * WALL_THICKNESS, on=s3d.Frame((0, CHANNEL_HEIGHT / 2, CHANNEL_LENGTH / 2), normal=(0, 1, 0)))