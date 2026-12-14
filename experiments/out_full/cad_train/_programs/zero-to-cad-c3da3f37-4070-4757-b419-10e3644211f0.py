import sand3d as s3d

CHUTE_LENGTH = 80.0
CHUTE_WIDTH = 40.0
CHUTE_HEIGHT = 30.0
WALL_THICKNESS = 3.0
RIB_WIDTH = 12.0
RIB_HEIGHT = 6.0
RIB_OFFSET = 15.0
CHAMFER_SIZE = 2.0

chute = s3d.box("Chute", CHUTE_LENGTH, CHUTE_WIDTH, CHUTE_HEIGHT)
s3d.chamfer(chute, CHAMFER_SIZE, edges="side")
cavity = s3d.at(s3d.box("Cavity", CHUTE_LENGTH - 2 * WALL_THICKNESS, CHUTE_WIDTH - 2 * WALL_THICKNESS, CHUTE_HEIGHT - WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(chute, cavity)
rib_center_x = -CHUTE_LENGTH / 2 + RIB_OFFSET + RIB_WIDTH / 2
rib = s3d.at(s3d.box("Rib", RIB_WIDTH, RIB_HEIGHT, WALL_THICKNESS), x=rib_center_x, z=-WALL_THICKNESS)
s3d.join(chute, rib)