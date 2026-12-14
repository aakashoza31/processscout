import sand3d as s3d

BASE_WIDTH = 80
BASE_HEIGHT = 50
BASE_THICKNESS = 8
BASE_CHAMFER = 0.5
RIB_WIDTH = 80
RIB_HEIGHT = 10
RIB_THICKNESS = 5
RIB_CHAMFER = 0.5

base = s3d.box("Base", BASE_WIDTH, BASE_HEIGHT, BASE_THICKNESS)
s3d.chamfer(base, BASE_CHAMFER, edges="top")
s3d.chamfer(base, BASE_CHAMFER, edges="bottom")
rib = s3d.at(s3d.box("Rib", RIB_WIDTH, RIB_HEIGHT, RIB_THICKNESS), z=BASE_THICKNESS)
s3d.chamfer(rib, RIB_CHAMFER, edges="top")
s3d.chamfer(rib, RIB_CHAMFER, edges="bottom")