import sand3d as s3d

OVERALL_SIZE = 80.0
THICKNESS = 12.0
CORNER_FILLET_RADIUS = 6.0
CENTRAL_POCKET_SIZE = 40.0
CENTRAL_POCKET_DEPTH = 10.0
SIDE_HOLE_DIAMETER = 6.0
SIDE_HOLE_SPACING = 15.0
SIDE_HOLE_ROWS = 2
SIDE_HOLE_COLUMNS = 3
EDGE_CHAMFER = 1.0

plate = s3d.extrude("Plate", s3d.rect(OVERALL_SIZE, OVERALL_SIZE, r=CORNER_FILLET_RADIUS), THICKNESS)
s3d.pocket(plate, s3d.rect(CENTRAL_POCKET_SIZE, CENTRAL_POCKET_SIZE, chamfer=EDGE_CHAMFER), depth=CENTRAL_POCKET_DEPTH, on=plate.face("top"))
side_hole_frames = [
    s3d.Frame((0, -SIDE_HOLE_SPACING, -1.5), normal=(1, 0, 0)),
    s3d.Frame((0, SIDE_HOLE_SPACING, -1.5), normal=(1, 0, 0)),
    s3d.Frame((0, -SIDE_HOLE_SPACING, 13.5), normal=(1, 0, 0)),
    s3d.Frame((0, SIDE_HOLE_SPACING, 13.5), normal=(1, 0, 0)),
]
s3d.hole(plate, SIDE_HOLE_DIAMETER, on=side_hole_frames)