import sand3d as s3d

WIDTH = 80.0
DEPTH = 60.0
THICKNESS = 8.0
EDGE_CHAMFER = 1.0
RIB_HEIGHT = 2.0
RIB_THICKNESS = 2.0
RIB_OFFSET = 10.0

base = s3d.extrude("Base", s3d.rect(WIDTH, DEPTH, chamfer=EDGE_CHAMFER), THICKNESS)
rib = s3d.at(s3d.box("Rib", WIDTH, RIB_THICKNESS, RIB_HEIGHT), y=RIB_OFFSET, z=-RIB_HEIGHT)
s3d.join(base, rib)