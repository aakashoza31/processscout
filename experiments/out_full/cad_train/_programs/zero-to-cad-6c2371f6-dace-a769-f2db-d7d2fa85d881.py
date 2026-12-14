import sand3d as s3d

RIB_LENGTH = 40.0
RIB_WIDTH = 10.0
RIB_HEIGHT = 5.0
CHAMFER_SIZE = 2.0

rib = s3d.box("Result", RIB_LENGTH, RIB_WIDTH, RIB_HEIGHT)
s3d.chamfer(rib, CHAMFER_SIZE, edges="all")