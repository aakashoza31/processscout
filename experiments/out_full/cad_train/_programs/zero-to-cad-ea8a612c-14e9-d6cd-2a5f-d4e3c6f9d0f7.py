import sand3d as s3d

OUTER_WIDTH = 100.0
OUTER_HEIGHT = 30.0
CHANNEL_LENGTH = 80.0
WALL_THICKNESS = 1.0
CHAMFER_SIZE = 0.5
HOLE_DIAMETER = 3.2
TAB_WIDTH = 20.0
TAB_HEIGHT = 15.0
TAB_THICKNESS = 4.0

body = s3d.box("Enclosed channel", OUTER_WIDTH, OUTER_HEIGHT, CHANNEL_LENGTH)
cavity = s3d.at(s3d.box("Cavity", OUTER_WIDTH - 2 * WALL_THICKNESS, OUTER_HEIGHT - 2 * WALL_THICKNESS, CHANNEL_LENGTH - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(body, cavity)
s3d.chamfer(body, CHAMFER_SIZE, edges="side")
tab = s3d.at(s3d.box("Mounting tab", TAB_THICKNESS, TAB_WIDTH, TAB_HEIGHT), x=-OUTER_WIDTH / 2 - TAB_THICKNESS / 2, y=0, z=(CHANNEL_LENGTH - TAB_HEIGHT) / 2)
s3d.join(body, tab)
s3d.hole(body, HOLE_DIAMETER, on=[(-20.0, -10.0), (20.0, -10.0), (-20.0, 10.0), (20.0, 10.0)])