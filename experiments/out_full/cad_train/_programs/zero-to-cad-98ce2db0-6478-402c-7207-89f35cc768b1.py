import sand3d as s3d

BASE_SIDE = 60.0
BASE_THICKNESS = 12.0
CENTRAL_HOLE_DIAMETER = 20.0
CENTRAL_HOLE_DEPTH = BASE_THICKNESS - 2.0
CORNER_HOLE_OFFSET = 8.0
CORNER_HOLE_DIAMETER = 6.0
CORNER_THROUGH_DIAMETER = 4.0
CORNER_CBORE_DEPTH = 4.0
FILLET_RADIUS = 3.0
CHAMFER_SIZE = 0.8
RIB_WIDTH = 6.0
RIB_HEIGHT = BASE_THICKNESS / 2.0

base = s3d.extrude("base", s3d.rect(BASE_SIDE, BASE_SIDE, r=FILLET_RADIUS), BASE_THICKNESS)
s3d.hole(base, CENTRAL_HOLE_DIAMETER, depth=CENTRAL_HOLE_DEPTH, on=base.face("top"))
corner_position = BASE_SIDE / 2.0 - CORNER_HOLE_OFFSET
s3d.hole(base, CORNER_THROUGH_DIAMETER, on=s3d.grid(2, 2, 2 * corner_position, 2 * corner_position))
s3d.hole(base, CORNER_THROUGH_DIAMETER, cbore=(CORNER_HOLE_DIAMETER, CORNER_CBORE_DEPTH), on=s3d.grid(2, 2, 2 * corner_position, 2 * corner_position))
rib_x = s3d.box("rib_x", BASE_SIDE, RIB_WIDTH, RIB_HEIGHT)
rib_x = s3d.at(rib_x, z=BASE_THICKNESS)
rib_y = s3d.box("rib_y", RIB_WIDTH, BASE_SIDE, RIB_HEIGHT)
rib_y = s3d.at(rib_y, z=BASE_THICKNESS + RIB_HEIGHT)
s3d.join(base, rib_x, rib_y)
s3d.chamfer(base, CHAMFER_SIZE, edges="top")