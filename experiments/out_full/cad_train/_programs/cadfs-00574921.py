import sand3d as s3d
PLATE_WIDTH = 94.0
PLATE_THICKNESS = 18.0
PLATE_LENGTH = 180.0
HOLE_DIAMETER = 5.5
HOLE_SPACING = 65.0
HOLE_COUNT = 2
HOLE_AXIS_MARGIN = 2.0
plate = s3d.box("Plate", PLATE_WIDTH, PLATE_THICKNESS, PLATE_LENGTH)
hole_frames = [s3d.Frame((0, 0, PLATE_LENGTH / 2 - HOLE_SPACING), normal=(1, 0, 0), up=(0, 0, 1)), s3d.Frame((0, 0, PLATE_LENGTH / 2 + HOLE_SPACING), normal=(1, 0, 0), up=(0, 0, 1))]
s3d.hole(plate, HOLE_DIAMETER, depth=PLATE_WIDTH + 2.0 * HOLE_AXIS_MARGIN, on=hole_frames)