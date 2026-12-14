import sand3d as s3d

PLATE_WIDTH = 80
PLATE_HEIGHT = 80
PLATE_THICKNESS = 8
POCKET_WIDTH = 30
POCKET_HEIGHT = 30
RIB_RADIUS = 20
RIB_HEIGHT = 4
RIB_WIDTH = 10
THROUGH_HOLE_DIA = 10
BLIND_HOLE_DIA = 5
BLIND_HOLE_DEPTH = 4
BLIND_HOLE_OFFSET = 30
CHAMFER_DIST = 1

plate = s3d.extrude("plate", s3d.rect(PLATE_WIDTH, PLATE_HEIGHT), PLATE_THICKNESS)
s3d.pocket(plate, s3d.rect(POCKET_WIDTH, POCKET_HEIGHT), depth=PLATE_THICKNESS)
center_rib = s3d.cylinder("center rib", RIB_RADIUS * 2, RIB_HEIGHT)
horizontal_rib = s3d.box("horizontal rib", RIB_WIDTH, PLATE_WIDTH, RIB_HEIGHT)
vertical_rib = s3d.box("vertical rib", PLATE_HEIGHT, RIB_WIDTH, RIB_HEIGHT)
s3d.join(plate, center_rib, horizontal_rib, vertical_rib)
s3d.hole(plate, THROUGH_HOLE_DIA)
s3d.hole(plate, BLIND_HOLE_DIA, depth=BLIND_HOLE_DEPTH, on=[(BLIND_HOLE_OFFSET, 0), (-BLIND_HOLE_OFFSET, 0), (0, BLIND_HOLE_OFFSET), (0, -BLIND_HOLE_OFFSET)])
s3d.chamfer(plate, CHAMFER_DIST, angle=30)
