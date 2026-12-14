import sand3d as s3d

LENGTH = 80.0
WIDTH = 50.0
HEIGHT = 20.0
WALL_THICKNESS = 2.0
RIB_WIDTH = 30.0
RIB_THICKNESS = 5.0
RIB_HEIGHT = 12.0
CHAMFER_DIST = 1.0

outer = s3d.box("outer", LENGTH, WIDTH, HEIGHT)
cavity = s3d.at(s3d.box("cavity", LENGTH - 2 * WALL_THICKNESS, WIDTH - 2 * WALL_THICKNESS, HEIGHT - WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(outer, cavity)
rib = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_THICKNESS, RIB_HEIGHT), x=LENGTH / 2 - WALL_THICKNESS - RIB_WIDTH / 2, z=WALL_THICKNESS)
s3d.join(outer, rib)
s3d.chamfer(outer, CHAMFER_DIST, edges="bottom")