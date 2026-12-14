import sand3d as s3d

OUTER_RADIUS = 40.0
PLATE_THICKNESS = 10.0
RIB_HEIGHT = 4.0
RIB_THICKNESS = 2.0
CENTRAL_POCKET_RADIUS = 15.0
CENTRAL_POCKET_DEPTH = 6.0
HOLE_DIAMETER = 6.0
HOLE_PATTERN_RADIUS = 30.0
HOLE_COUNT = 10
CHAMFER_SIZE = 0.5

plate = s3d.extrude("BasePlate", s3d.polygon(6, OUTER_RADIUS), PLATE_THICKNESS)
rib_outer = s3d.extrude("RibOuter", s3d.polygon(6, OUTER_RADIUS + RIB_THICKNESS), RIB_HEIGHT)
rib_inner = s3d.extrude("RibInner", s3d.polygon(6, OUTER_RADIUS), RIB_HEIGHT)
rib = s3d.cut(rib_outer, rib_inner)
s3d.join(plate, rib)
s3d.pocket(plate, s3d.circle(CENTRAL_POCKET_RADIUS * 2), depth=CENTRAL_POCKET_DEPTH, on=plate.face("top"))
s3d.chamfer(plate, CHAMFER_SIZE, edges="top")