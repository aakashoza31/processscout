import sand3d as s3d

LENGTH = 80.0
WIDTH = 30.0
THICKNESS = 15.0
CHAMFER_SIZE = 1.0
WALL_THICKNESS = 3.0
GROOVE_WIDTH = 8.0
GROOVE_DEPTH = 6.0
GROOVE_LENGTH = 60.0
OPENING_RADIUS = 6.0
FILLET_RADIUS = 0.5
MOUNT_HOLE_DIA = 4.0
MOUNT_HOLE_SPACING = 40.0
KNOB_RADIUS = 5.0
KNOB_HEIGHT = 5.0

plate_x = -KNOB_RADIUS / 2
base = s3d.extrude("part", s3d.rect(LENGTH, WIDTH, chamfer=CHAMFER_SIZE), THICKNESS)
base = s3d.at(base, x=plate_x)
side_frame = s3d.Frame((plate_x, WIDTH / 2, THICKNESS / 2), normal=(0, 1, 0), up=(0, 0, 1))
s3d.pocket(base, s3d.rect(GROOVE_LENGTH, GROOVE_WIDTH), depth=GROOVE_DEPTH / 2, on=side_frame)
s3d.hole(base, OPENING_RADIUS * 2, on=s3d.Frame((plate_x, 0, 0)))
s3d.hole(base, MOUNT_HOLE_DIA, on=s3d.grid(2, 1, MOUNT_HOLE_SPACING, on=s3d.Frame((plate_x, 0, 0))))
knob = s3d.at(s3d.cylinder("knob", KNOB_RADIUS * 2, KNOB_HEIGHT), x=LENGTH / 2 + plate_x, z=(THICKNESS - KNOB_HEIGHT) / 2)
s3d.join(base, knob)