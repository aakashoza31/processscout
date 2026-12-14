import sand3d as s3d

RIB_WIDTH = 6.0
RIB_HEIGHT = 4.0
RIB_LENGTH = 80.0 - 2 * 5.0
CHAMFER_DISTANCE = 1.0

rib = s3d.extrude("rib", s3d.rect(RIB_WIDTH, RIB_LENGTH, chamfer=CHAMFER_DISTANCE), RIB_HEIGHT)