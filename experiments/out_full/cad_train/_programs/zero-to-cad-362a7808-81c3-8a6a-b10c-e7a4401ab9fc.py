import sand3d as s3d

OUTER_WIDTH = 30.0
CHANNEL_HEIGHT = 30.0
CHANNEL_LENGTH = 100.0
WALL_THICKNESS = 2.0
NOTCH_WIDTH = 8.0
NOTCH_DEPTH = 5.0
HOLE_DIAMETER = 4.0
HOLE_SPACING = CHANNEL_LENGTH / 11.0
CHAMFER_DISTANCE = 0.5

inner_width = OUTER_WIDTH - 2 * WALL_THICKNESS
inner_height = CHANNEL_HEIGHT - 2 * WALL_THICKNESS
cutter_depth = 2 * WALL_THICKNESS
hole_count = 12

outer = s3d.extrude("Channel", s3d.poly([
    (-OUTER_WIDTH / 2 + CHAMFER_DISTANCE, -CHANNEL_HEIGHT / 2),
    (OUTER_WIDTH / 2 - CHAMFER_DISTANCE, -CHANNEL_HEIGHT / 2),
    (OUTER_WIDTH / 2, -CHANNEL_HEIGHT / 2 + CHAMFER_DISTANCE),
    (OUTER_WIDTH / 2, CHANNEL_HEIGHT / 2 - CHAMFER_DISTANCE),
    (OUTER_WIDTH / 2 - CHAMFER_DISTANCE, CHANNEL_HEIGHT / 2),
    (-OUTER_WIDTH / 2 + CHAMFER_DISTANCE, CHANNEL_HEIGHT / 2),
    (-OUTER_WIDTH / 2, CHANNEL_HEIGHT / 2 - CHAMFER_DISTANCE),
    (-OUTER_WIDTH / 2, -CHANNEL_HEIGHT / 2 + CHAMFER_DISTANCE),
]), CHANNEL_LENGTH)

cavity = s3d.at(s3d.box("Hollow", inner_width, inner_height, CHANNEL_LENGTH - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(outer, cavity)

notch = s3d.at(s3d.box("Notch", cutter_depth, NOTCH_WIDTH, NOTCH_DEPTH), x=-OUTER_WIDTH / 2 + cutter_depth / 2, z=CHANNEL_LENGTH / 2 - NOTCH_DEPTH / 2)
s3d.cut(outer, notch)

holes = s3d.grid(hole_count, 1, HOLE_SPACING).move(x=-CHANNEL_LENGTH / 2 + HOLE_SPACING / 2 + (hole_count - 1) * HOLE_SPACING / 2)
s3d.hole(outer, HOLE_DIAMETER, on=holes, depth=cutter_depth)
