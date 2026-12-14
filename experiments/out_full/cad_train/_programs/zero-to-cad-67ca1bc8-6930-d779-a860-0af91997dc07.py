import sand3d as s3d

BASE_WIDTH = 30.0
BASE_LENGTH = 100.0
BASE_THICKNESS = 8.0
RIB_MARGIN = 10.0
RIB_SPACING = 12.0
RIB_WIDTH = 4.0
RIB_HEIGHT = 4.0
HOLE_DIAMETER = 4.5
HOLE_DEPTH = 6.0
HOLE_SPACING = 20.0
HOLE_EDGE_OFFSET = 8.0
EDGE_CHAMFER = 0.8

rib_count = int((BASE_LENGTH - 2 * RIB_MARGIN) // RIB_SPACING)
plate = s3d.box("WallMountStrut", BASE_WIDTH, BASE_LENGTH, BASE_THICKNESS)
rib = s3d.box("Rib", RIB_WIDTH, BASE_WIDTH, RIB_HEIGHT)
ribs = s3d.at(rib, on=s3d.grid(1, rib_count, RIB_SPACING).move(y=-BASE_LENGTH / 2 + RIB_MARGIN + RIB_SPACING / 2), z=BASE_THICKNESS)
plate = s3d.join(plate, ribs)
s3d.chamfer(plate, EDGE_CHAMFER, edges="side")