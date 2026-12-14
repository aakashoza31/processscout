import sand3d as s3d

JAW_LENGTH = 70.0
JAW_WIDTH = 30.0
TIP_LENGTH = 15.0
JAW_THICKNESS = 8.0
CHAMFER_DIST = 1.0

jaw = s3d.extrude("jaw", s3d.poly([(0, 0), (JAW_LENGTH - TIP_LENGTH, 0), (JAW_LENGTH, JAW_WIDTH / 2), (JAW_LENGTH - TIP_LENGTH, JAW_WIDTH), (0, JAW_WIDTH)]), JAW_THICKNESS)
s3d.chamfer(jaw, CHAMFER_DIST, edges="all", angle=30)
s3d.at(jaw, x=-JAW_LENGTH / 2, y=-JAW_WIDTH / 2)
