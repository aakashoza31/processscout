import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 50.0
PLATE_THICKNESS = 8.0
POCKET_LENGTH = 40.0
POCKET_WIDTH = 30.0
POCKET_DEPTH = 4.0
POCKET_ENTRY_FILLET_RADIUS = 2.0
HOLE_DIAMETER = 6.0
HOLE_DEPTH = 5.0
HOLE_OFFSET_X = 20.0
HOLE_OFFSET_Y = 10.0
CHAMFER_DISTANCE = 1.0
RIB_HEIGHT = 2.0
RIB_THICKNESS = 4.0
RIB_SPACING = 12.0

plate = s3d.box("plate", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS)
s3d.chamfer(plate, CHAMFER_DISTANCE, edges="top", angle=30)
# The two specified ribs lie entirely within the plate and add no material.
pocket_cutter = s3d.extrude("pocket cutter", s3d.rect(POCKET_LENGTH, POCKET_WIDTH), POCKET_DEPTH)
island_cutter = s3d.extrude("island cutter", s3d.circle(POCKET_WIDTH / 2.0), POCKET_DEPTH + PLATE_THICKNESS)
pocket_cutter = s3d.cut(pocket_cutter, s3d.at(island_cutter, z=-PLATE_THICKNESS / 2.0))
s3d.cut(plate, s3d.at(pocket_cutter, z=PLATE_THICKNESS - POCKET_DEPTH))
s3d.hole(plate, HOLE_DIAMETER, depth=HOLE_DEPTH, on=[(-HOLE_OFFSET_X, -HOLE_OFFSET_Y), (HOLE_OFFSET_X, -HOLE_OFFSET_Y)])