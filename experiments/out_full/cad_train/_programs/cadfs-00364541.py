import sand3d as s3d
PLATE_WIDTH = 40
PLATE_HEIGHT = 60
PLATE_DEPTH = 12.6
HOLE_RADIUS = 2.5
HOLE_1_X = 10
HOLE_1_Z = 11.25
HOLE_2_X = 9.3
HOLE_2_Z = 41.6
plate = s3d.box("Plate", PLATE_WIDTH, PLATE_DEPTH, PLATE_HEIGHT)
hole_frames = [s3d.Frame(origin=(HOLE_1_X - PLATE_WIDTH / 2, -PLATE_DEPTH / 2, HOLE_1_Z - PLATE_HEIGHT / 2), normal=(0, 1, 0), up=(0, 0, 1)), s3d.Frame(origin=(HOLE_2_X - PLATE_WIDTH / 2, -PLATE_DEPTH / 2, HOLE_2_Z - PLATE_HEIGHT / 2), normal=(0, 1, 0), up=(0, 0, 1))]
s3d.hole(plate, 2 * HOLE_RADIUS, on=hole_frames)