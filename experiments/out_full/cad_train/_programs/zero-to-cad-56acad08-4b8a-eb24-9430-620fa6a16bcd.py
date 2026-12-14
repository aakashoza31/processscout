import sand3d as s3d

ENCLOSURE_LENGTH = 80.0
ENCLOSURE_WIDTH = 60.0
ENCLOSURE_HEIGHT = 30.0
WALL_THICKNESS = 2.0
RIB_THICKNESS = 3.0
RIB_HEIGHT = 20.0
RIB_SPACING = 12.0
FRONT_CHAMFER = 1.5
HOLE_DIAMETER = 4.0
HOLE_ROWS = 3
HOLE_COLS = 4
HOLE_MARGIN = 5.0

inner_length = ENCLOSURE_LENGTH - 2 * WALL_THICKNESS
inner_width = ENCLOSURE_WIDTH - 2 * WALL_THICKNESS
inner_height = ENCLOSURE_HEIGHT - WALL_THICKNESS
rib_count = int((inner_width - RIB_SPACING) // RIB_SPACING) + 1
outline = s3d.poly([(-ENCLOSURE_LENGTH / 2, -ENCLOSURE_WIDTH / 2), (ENCLOSURE_LENGTH / 2, -ENCLOSURE_WIDTH / 2), (ENCLOSURE_LENGTH / 2, ENCLOSURE_WIDTH / 2 - FRONT_CHAMFER), (ENCLOSURE_LENGTH / 2 - FRONT_CHAMFER, ENCLOSURE_WIDTH / 2), (-ENCLOSURE_LENGTH / 2 + FRONT_CHAMFER, ENCLOSURE_WIDTH / 2), (-ENCLOSURE_LENGTH / 2, ENCLOSURE_WIDTH / 2 - FRONT_CHAMFER)])
enclosure = s3d.extrude("enclosure", outline, ENCLOSURE_HEIGHT)
cavity = s3d.at(s3d.box("cavity", inner_length, inner_width, inner_height), z=WALL_THICKNESS)
s3d.cut(enclosure, cavity)
left_ribs = s3d.at(s3d.box("left rib", RIB_THICKNESS, RIB_THICKNESS, RIB_HEIGHT), on=s3d.grid(1, rib_count, 0, RIB_SPACING).move(x=-(ENCLOSURE_LENGTH / 2 - RIB_THICKNESS / 2), z=WALL_THICKNESS - RIB_HEIGHT / 2))
right_ribs = s3d.at(s3d.box("right rib", RIB_THICKNESS, RIB_THICKNESS, RIB_HEIGHT), on=s3d.grid(1, rib_count, 0, RIB_SPACING).move(x=ENCLOSURE_LENGTH / 2 - RIB_THICKNESS / 2, z=WALL_THICKNESS - RIB_HEIGHT / 2))
s3d.join(enclosure, left_ribs, right_ribs)
hole_span_x = inner_length - 2 * HOLE_MARGIN
hole_span_y = inner_width - 2 * HOLE_MARGIN
holes = s3d.grid(HOLE_COLS, HOLE_ROWS, hole_span_x / (HOLE_COLS - 1), hole_span_y / (HOLE_ROWS - 1))
s3d.hole(enclosure, HOLE_DIAMETER, on=holes)