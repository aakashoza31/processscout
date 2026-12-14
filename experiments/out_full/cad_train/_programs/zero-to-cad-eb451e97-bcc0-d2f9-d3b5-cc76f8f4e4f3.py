import sand3d as s3d
BLOCK_LENGTH = 80.0
BLOCK_WIDTH = 60.0
BLOCK_THICKNESS = 12.0
RAISED_PLATE_LENGTH = 40.0
RAISED_PLATE_WIDTH = 30.0
RAISED_PLATE_HEIGHT = 4.0
CORNER_PADDING = 10.0
CBORE_HOLE_RADIUS = 2.0
CBORE_OUTER_RADIUS = 4.0
CBORE_DEPTH = 3.0
FILLET_RADIUS = 3.0
CHAMFER_SIZE = 0.8
GROOVE_WIDTH = 20.0
GROOVE_DEPTH = 6.0
base = s3d.fillet(s3d.extrude("base", s3d.rect(BLOCK_LENGTH, BLOCK_WIDTH), BLOCK_THICKNESS), FILLET_RADIUS)
plate = s3d.fillet(s3d.at(s3d.extrude("raised plate", s3d.rect(RAISED_PLATE_LENGTH, RAISED_PLATE_WIDTH), RAISED_PLATE_HEIGHT), z=BLOCK_THICKNESS), FILLET_RADIUS)
s3d.join(base, plate)
s3d.chamfer(base, CHAMFER_SIZE, edges="top", angle=30)
s3d.hole(base, CBORE_HOLE_RADIUS * 2, on=s3d.grid(2, 2, BLOCK_LENGTH - 2 * CORNER_PADDING, BLOCK_WIDTH - 2 * CORNER_PADDING), cbore=(CBORE_OUTER_RADIUS * 2, CBORE_DEPTH))
groove_profile = s3d.poly([(0, -GROOVE_WIDTH / 2), (GROOVE_DEPTH, 0), (0, GROOVE_WIDTH / 2)])
groove = s3d.extrude("V groove tool", groove_profile, GROOVE_DEPTH)
positive = s3d.at(s3d.copy(groove), x=BLOCK_LENGTH / 2 - GROOVE_DEPTH, z=BLOCK_THICKNESS / 2, ry=90)
negative = s3d.at(groove, x=-BLOCK_LENGTH / 2 + GROOVE_DEPTH, z=BLOCK_THICKNESS / 2, ry=-90)
s3d.cut(base, positive, negative)