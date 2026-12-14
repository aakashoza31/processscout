import sand3d as s3d

STRIP_WIDTH = 80.0
STRIP_HEIGHT = 12.0
STRIP_LENGTH = 100.0
RIB_WIDTH = 30.0
RIB_HEIGHT = 8.0
RIB_THICK = 4.0
CHAMFER_DISTANCE = 1.0

base = s3d.box("Base", STRIP_WIDTH, STRIP_HEIGHT, STRIP_LENGTH)
rib = s3d.extrude("Rib", s3d.rect(RIB_WIDTH, RIB_HEIGHT), RIB_THICK, taper=0)
rib = s3d.at(rib, z=STRIP_LENGTH)
s3d.chamfer(rib, CHAMFER_DISTANCE, edges="top")
s3d.join(base, rib)