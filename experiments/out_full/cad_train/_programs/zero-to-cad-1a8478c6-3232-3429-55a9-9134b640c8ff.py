import sand3d as s3d

PLATE_WIDTH = 80.0
PLATE_DEPTH = 60.0
PLATE_THICKNESS = 8.0
PLATE_CHAMFER = 1.0
TAB_WIDTH = 12.0
TAB_HEIGHT = 8.0
TAB_OFFSET = 4.0
SOCKET_WIDTH = 55.0
SOCKET_DEPTH = 45.0
SOCKET_CAVITY_DEPTH = 30.0
SOCKET_CORNER_FILLET = 3.0
SOCKET_BOTTOM_CHAMFER = 0.8
HOLE_DIAMETER = 6.0
RIB_WIDTH = 10.0
RIB_LENGTH = 20.0
RIB_HEIGHT = 4.0
RIB_OFFSET = 2.0

plate = s3d.at(s3d.extrude("XMountSocket", s3d.rect(PLATE_WIDTH, PLATE_DEPTH), PLATE_THICKNESS), x=-6)
tabs = s3d.at(s3d.extrude("tabs", s3d.rect(TAB_WIDTH, TAB_HEIGHT), PLATE_THICKNESS), on=s3d.grid(2, 1, TAB_WIDTH, 0).move(x=34, y=0))
rib = s3d.at(s3d.extrude("rib", s3d.rect(RIB_WIDTH, RIB_LENGTH), RIB_HEIGHT), x=34, y=2)
s3d.join(plate, tabs, rib)
s3d.hole(plate, HOLE_DIAMETER, on=(34, 30), depth=PLATE_THICKNESS + 2 * (PLATE_CHAMFER + SOCKET_BOTTOM_CHAMFER))
s3d.chamfer(plate, PLATE_CHAMFER, edges="bottom", angle=30)