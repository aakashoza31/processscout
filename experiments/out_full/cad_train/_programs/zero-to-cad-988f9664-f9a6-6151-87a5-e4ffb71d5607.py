import sand3d as s3d

BASE_SIZE = 80.0
BASE_THICKNESS = 12.0
FILLET_RADIUS = 3.0
RIB_WIDTH = 10.0
RIB_MARGIN = 5.0
RIB_HEIGHT = 8.0
CHAMFER_SIZE = 0.8

base = s3d.extrude("Base", s3d.rect(BASE_SIZE, BASE_SIZE, r=FILLET_RADIUS), BASE_THICKNESS)
rib_length = BASE_SIZE - 2 * RIB_MARGIN
rib = s3d.at(s3d.extrude("Rib", s3d.rect(RIB_WIDTH, rib_length), RIB_HEIGHT), z=BASE_THICKNESS)
s3d.chamfer(rib, CHAMFER_SIZE, edges="top")