import sand3d as s3d

TAB_WIDTH = 70.0
TAB_LENGTH = 30.0
TAB_THICKNESS = 5.0
RIB_WIDTH = 20.0
RIB_LENGTH = 10.0
RIB_HEIGHT = 3.0
CHAMFER = 0.8
HOLE_DIAMETER = 4.0
HOLE_SPACING_X = 25.0
HOLE_SPACING_Y = 12.0

base = s3d.extrude("base", s3d.rect(TAB_WIDTH, TAB_LENGTH, chamfer=CHAMFER), TAB_THICKNESS)
rib = s3d.extrude("rib", s3d.rect(RIB_WIDTH, RIB_LENGTH, chamfer=CHAMFER), RIB_HEIGHT)
rib = s3d.at(rib, z=TAB_THICKNESS)
s3d.join(base, rib)
s3d.hole(base, HOLE_DIAMETER, depth=TAB_THICKNESS + RIB_HEIGHT, on=s3d.grid(2, 2, HOLE_SPACING_X, HOLE_SPACING_Y))