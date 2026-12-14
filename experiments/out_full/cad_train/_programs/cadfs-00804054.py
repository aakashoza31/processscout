import sand3d as s3d

PLATE_WIDTH = 83.2
PLATE_HEIGHT = 83.2
WING_WIDTH = 19.0
HOLE_RADIUS = 3.0
HOLE_X_OFFSET = 9.0
HOLE_Y_LOWER = 15.0
HOLE_Y_UPPER = 68.2
PLATE_DEPTH = 11.58
WING_DEPTH = 7.54
SKETCH_OFFSET = 25.0

plate_z = SKETCH_OFFSET - (SKETCH_OFFSET - WING_DEPTH / 2)
plate = s3d.at(s3d.box("plate", PLATE_WIDTH, PLATE_HEIGHT, PLATE_DEPTH), z=plate_z, anchor="bottom")
# Center the plate and its adjoining wings in XY; the source's lower wing surface is z=0.
plate = s3d.at(plate, x=0, y=0)
left_wing = s3d.at(s3d.box("left wing", WING_WIDTH, PLATE_HEIGHT, WING_DEPTH), x=-PLATE_WIDTH/2-WING_WIDTH/2, y=0)
right_wing = s3d.at(s3d.box("right wing", WING_WIDTH, PLATE_HEIGHT, WING_DEPTH), x=PLATE_WIDTH/2+WING_WIDTH/2, y=0)
s3d.join(plate, left_wing, right_wing)
hole_frames = [s3d.Frame((x, y, 0)) for x in (-PLATE_WIDTH/2-HOLE_X_OFFSET, PLATE_WIDTH/2+HOLE_X_OFFSET) for y in (HOLE_Y_LOWER-PLATE_HEIGHT/2, HOLE_Y_UPPER-PLATE_HEIGHT/2)]
s3d.hole(plate, 2*HOLE_RADIUS, depth=WING_DEPTH, on=hole_frames)