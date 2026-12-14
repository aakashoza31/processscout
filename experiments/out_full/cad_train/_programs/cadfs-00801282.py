import sand3d as s3d

OUTER_HALF_WIDTH = 134
OUTER_HALF_HEIGHT = 292
WINDOW_HALF_WIDTH = 117.5
WINDOW_BOTTOM = 62
WINDOW_TOP = 230
EXTRUSION_DEPTH = 16
EXTRUSION_OFFSET = 25

plate_frame = s3d.Frame((0, EXTRUSION_OFFSET, 0), normal=(0, 1, 0), up=(0, 0, 1))
plate = s3d.extrude("Plate", s3d.rect(2 * OUTER_HALF_WIDTH, 2 * OUTER_HALF_HEIGHT), EXTRUSION_DEPTH, on=plate_frame)
window_frame = s3d.Frame((0, EXTRUSION_OFFSET - 1, (WINDOW_BOTTOM + WINDOW_TOP) / 2), normal=(0, 1, 0), up=(0, 0, 1))
window = s3d.extrude("Window cutter", s3d.rect(2 * WINDOW_HALF_WIDTH, WINDOW_TOP - WINDOW_BOTTOM), EXTRUSION_DEPTH + 2, on=window_frame)
s3d.cut(plate, window)