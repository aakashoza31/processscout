import sand3d as s3d

HALF_WIDTH = 49.4665
HALF_LENGTH = 66.1289
HEIGHT = 67.31
INNER_BOTTOM = 43.47
SHOULDER_X = 47.56
SHOULDER_Z = 16.51
OUTER_SLOPE_X = 48.06
LOWER_OUTER_Z = 24.06
UPPER_OUTER_Z = 24.638
UPPER_SHOULDER_X = 48.54
UPPER_SHOULDER_Z = 32.258
TOP_INNER_X = 40.52
SLOT_WIDTH = 5.99
SLOT_HEIGHT = 12.93
SLOT_BOTTOM = 41.09
SLOT_DEPTH = 12.7
HOLE_RADIUS = 2.8575
HOLE_DEPTH = 9.144

section = s3d.poly([
    (-INNER_BOTTOM, 0), (-SHOULDER_X, SHOULDER_Z),
    (-OUTER_SLOPE_X, SHOULDER_Z), (-HALF_WIDTH, LOWER_OUTER_Z),
    (-HALF_WIDTH, UPPER_OUTER_Z), (-UPPER_SHOULDER_X, UPPER_SHOULDER_Z),
    (-SHOULDER_X, UPPER_SHOULDER_Z), (-TOP_INNER_X, HEIGHT),
    (TOP_INNER_X, HEIGHT), (SHOULDER_X, UPPER_SHOULDER_Z),
    (UPPER_SHOULDER_X, UPPER_SHOULDER_Z), (HALF_WIDTH, UPPER_OUTER_Z),
    (HALF_WIDTH, LOWER_OUTER_Z), (OUTER_SLOPE_X, SHOULDER_Z),
    (SHOULDER_X, SHOULDER_Z), (INNER_BOTTOM, 0)
])
body = s3d.extrude("ParametricBody", section, 2 * HALF_LENGTH, both=True, on=s3d.Frame((0, 0, 0), normal=(0, -1, 0), up=(0, 0, 1)))
slots = s3d.extrude("slot cutter", s3d.rect(SLOT_WIDTH, SLOT_HEIGHT), SLOT_DEPTH + 1)
# Recovered, nonuniformly spaced slot center x coordinates in the end-face sketch.
SLOT_CENTERS_X = [-20.92, -7.9, 8.77, 21.06]
slot_frames = [s3d.Frame((x, HALF_LENGTH, SLOT_BOTTOM + SLOT_HEIGHT / 2), normal=(0, -1, 0), up=(0, 0, 1)) for x in SLOT_CENTERS_X]
s3d.cut(body, s3d.at(slots, on=slot_frames))
hole_tool = s3d.cylinder("blind hole tool", 2 * HOLE_RADIUS, HOLE_DEPTH)
# Four hole center coordinates (x, z), in millimetres, rounded to 0.01 from the end-face sketch.
HOLE_CENTERS_XZ = [(-35.00, -41.68), (35.00, -41.68), (35.00, 39.32), (-35.00, 39.32)]
hole_frames = [s3d.Frame((x, HALF_LENGTH, z), normal=(0, -1, 0), up=(0, 0, 1)) for x, z in HOLE_CENTERS_XZ]
s3d.cut(body, s3d.at(hole_tool, on=hole_frames))