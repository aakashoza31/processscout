import sand3d as s3d

PLATE_WIDTH = 100.0
PLATE_HEIGHT = 50.0
PLATE_THICKNESS = 15.0
EDGE_RADIUS = 5.0
SKETCH_OFFSET = 25.0
HOLE_X = -41.7
HOLE_Z = 16.7
HOLE_RADIUS = 2.5

plate = s3d.box("Plate", PLATE_WIDTH, PLATE_THICKNESS, PLATE_HEIGHT)
s3d.fillet(plate, EDGE_RADIUS, edges="all")
hole_frame = s3d.Frame(origin=(0, -PLATE_THICKNESS / 2, 0), normal=(0, -1, 0), up=(0, 0, 1)).move(x=HOLE_X, y=HOLE_Z + PLATE_HEIGHT / 2)
s3d.hole(plate, 2 * HOLE_RADIUS, on=hole_frame)