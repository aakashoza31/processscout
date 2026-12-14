import sand3d as s3d
LENGTH = 80.0
WIDTH = 60.0
HEIGHT = 30.0
WALL_THICKNESS = 2.0
GROOVE_LENGTH = 50.0
GROOVE_WIDTH = 12.0
GROOVE_DEPTH = 5.0
GROOVE_ROUND = 3.0
RIB_LENGTH = 70.0
RIB_WIDTH = 10.0
RIB_HEIGHT = 6.0
RIB_ROUND = 2.0
MOUNT_HOLE_DIA = 4.0
MOUNT_HOLE_OFFSET = 10.0
CHAMFER_SIZE = 0.8
housing = s3d.box("Housing", LENGTH, WIDTH, HEIGHT)
s3d.shell(housing, WALL_THICKNESS, open="top bottom")
s3d.hole(housing, GROOVE_ROUND * 2, depth=GROOVE_DEPTH, on=s3d.Frame((LENGTH / 2 + 0.01, 0, HEIGHT / 2), normal=(-1, 0, 0)))
s3d.chamfer(housing, CHAMFER_SIZE, edges="side", angle=30)