import sand3d as s3d

PLATE_LENGTH = 200.0
PLATE_WIDTH = 50.0
PLATE_THICKNESS = 3.5
MAIN_HOLE_RADIUS = 11.0
MAIN_HOLE_SPACING = 50.0
MAIN_HOLE_COUNT = 3
SIDE_HOLE_RADIUS = 1.0
SIDE_HOLE_OFFSET = 15.0
SIDE_HOLE_DEPTH = 15.0

plate = s3d.box("Plate", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS)
s3d.hole(plate, 2 * MAIN_HOLE_RADIUS, on=s3d.grid(MAIN_HOLE_COUNT, 1, MAIN_HOLE_SPACING))
side_hole_frames = [
    s3d.Frame((PLATE_LENGTH / 2, SIDE_HOLE_OFFSET, 0), normal=(-1, 0, 0)),
    s3d.Frame((PLATE_LENGTH / 2, -SIDE_HOLE_OFFSET, 0), normal=(-1, 0, 0)),
    s3d.Frame((-PLATE_LENGTH / 2, SIDE_HOLE_OFFSET, 0), normal=(1, 0, 0)),
    s3d.Frame((-PLATE_LENGTH / 2, -SIDE_HOLE_OFFSET, 0), normal=(1, 0, 0)),
]
s3d.hole(plate, 2 * SIDE_HOLE_RADIUS, depth=SIDE_HOLE_DEPTH, on=side_hole_frames)