import sand3d as s3d

WIDTH = 80.0
HEIGHT = 60.0
THICKNESS = 10.0
CHAMFER = 1.0
RIB_WIDTH = 30.0
RIB_LENGTH = 40.0
RIB_THICKNESS = 5.0
HOLE_DIAMETER = 10.0
HOLE_DEPTH = 8.0

base = s3d.extrude("Base", s3d.rect(WIDTH, HEIGHT, chamfer=CHAMFER), THICKNESS)
rib = s3d.at(s3d.box("Rib", RIB_WIDTH, RIB_LENGTH, RIB_THICKNESS), z=THICKNESS)
s3d.join(base, rib)
s3d.hole(base, HOLE_DIAMETER, depth=HOLE_DEPTH, on=base.face("top"))