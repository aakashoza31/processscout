import sand3d as s3d

PLATE_WIDTH = 80.0
PLATE_HEIGHT = 60.0
PLATE_THICKNESS = 8.0
HOLE_DIAMETER = 12.0
CORNER_RADIUS = 2.0
RIB_WIDTH = 30.0
RIB_HEIGHT = 20.0
RIB_THICKNESS = 4.0
RIB_OFFSET = 10.0
CHAMFER_DIST = 1.0

base = s3d.extrude("Base", s3d.rect(PLATE_WIDTH, PLATE_HEIGHT, r=CORNER_RADIUS), PLATE_THICKNESS)
rib = s3d.extrude("Rib", s3d.rect(RIB_WIDTH, RIB_HEIGHT, r=CORNER_RADIUS), RIB_THICKNESS, on=base.face("top"))
rib = s3d.at(rib, x=-PLATE_WIDTH / 2 + RIB_OFFSET + RIB_WIDTH / 2, y=-PLATE_HEIGHT / 2 + RIB_OFFSET + RIB_HEIGHT / 2)
s3d.chamfer(rib, CHAMFER_DIST, edges="top")
s3d.join(base, rib)
s3d.hole(base, HOLE_DIAMETER)
