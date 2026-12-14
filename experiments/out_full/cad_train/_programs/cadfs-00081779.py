import sand3d as s3d

PLATE_RADIUS = 327.025
PLATE_DEPTH = 6.35
OUTER_FILLET_RADIUS = 5.08
HOLE_DIAMETER = 7.9375
HOLE_X_PITCH = 469.9
HOLE_Y_PITCH = 109.5375
HOLE_GRID_X = -1.35

plate = s3d.cylinder("plate", 2 * PLATE_RADIUS, PLATE_DEPTH)
s3d.fillet(plate, OUTER_FILLET_RADIUS, edges="bottom")
hole_frames = s3d.grid(2, 3, HOLE_X_PITCH, HOLE_Y_PITCH).move(x=HOLE_GRID_X)
s3d.hole(plate, HOLE_DIAMETER, on=hole_frames)