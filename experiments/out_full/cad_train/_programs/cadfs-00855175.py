import sand3d as s3d
PLATE_SIDE = 590.55
PLATE_DEPTH = 19.05
GROOVE_WIDTH = 3.175
GROOVE_DEPTH = 3.175
BACK_RECESS_DEPTH = 9.525
FRAME_OFFSET = 12.7
CUTTER_EXTRA = 1.0
GROOVE_PITCH = 53.975
GROOVE_START = -244.475
GROOVE_COUNT = 10

plate = s3d.box("Plate", PLATE_SIDE, PLATE_SIDE, PLATE_DEPTH)
vertical = s3d.box("Vertical groove cutter", GROOVE_WIDTH, PLATE_SIDE + 2 * CUTTER_EXTRA, GROOVE_DEPTH + CUTTER_EXTRA)
horizontal = s3d.box("Horizontal groove cutter", PLATE_SIDE + 2 * CUTTER_EXTRA, GROOVE_WIDTH, GROOVE_DEPTH + CUTTER_EXTRA)
vertical_frames = [s3d.Frame((GROOVE_START + i * GROOVE_PITCH, 0, PLATE_DEPTH - GROOVE_DEPTH)) for i in range(GROOVE_COUNT)]
horizontal_frames = [s3d.Frame((0, GROOVE_START + i * GROOVE_PITCH, PLATE_DEPTH - GROOVE_DEPTH)) for i in range(GROOVE_COUNT)]
plate = s3d.cut(plate, s3d.at(vertical, on=vertical_frames), s3d.at(horizontal, on=horizontal_frames))
recess_side = PLATE_SIDE - 2 * FRAME_OFFSET
recess = s3d.box("Back recess cutter", recess_side, recess_side, BACK_RECESS_DEPTH + CUTTER_EXTRA)
recess = s3d.at(recess, z=0)
plate = s3d.cut(plate, recess)