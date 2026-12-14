import sand3d as s3d

LEG_LENGTH = 80.0
LEG_WIDTH = 20.0
DEPTH = 15.0
WALL_THICKNESS = 5.0
RIB_THICKNESS = 4.0
HOLE_DIAMETER = 4.0
CHAMFER_DISTANCE = 1.0
HOLE_SPACING = 12.0
HOLE_ROWS_X = 3
HOLE_ROWS_Y = 2

inner_leg_width = LEG_WIDTH - 2 * WALL_THICKNESS
inner_leg_length = LEG_LENGTH - 2 * WALL_THICKNESS
outer = s3d.join(
    s3d.box("outer x", LEG_WIDTH, LEG_LENGTH, DEPTH),
    s3d.box("outer y", LEG_LENGTH, LEG_WIDTH, DEPTH),
)
inner = s3d.join(
    s3d.box("inner x", inner_leg_width, inner_leg_length, DEPTH),
    s3d.box("inner y", inner_leg_length, inner_leg_width, DEPTH),
)
frame = s3d.cut(outer, inner)
rib_x = s3d.at(s3d.box("rib x", RIB_THICKNESS, inner_leg_width, DEPTH - 2 * WALL_THICKNESS), x=LEG_LENGTH / 2 - RIB_THICKNESS / 2, z=WALL_THICKNESS)
rib_y = s3d.at(s3d.box("rib y", inner_leg_width, RIB_THICKNESS, DEPTH - 2 * WALL_THICKNESS), y=LEG_LENGTH / 2 - RIB_THICKNESS / 2, z=WALL_THICKNESS)
s3d.join(frame, rib_x, rib_y)
s3d.chamfer(frame, CHAMFER_DISTANCE, angle=30)
x_end = s3d.Frame((LEG_LENGTH / 2, 0, DEPTH / 2), normal=(1, 0, 0))
y_end = s3d.Frame((0, LEG_LENGTH / 2, DEPTH / 2), normal=(0, 1, 0))
s3d.hole(frame, HOLE_DIAMETER, on=s3d.grid(HOLE_ROWS_X, 1, HOLE_SPACING, on=x_end))
s3d.hole(frame, HOLE_DIAMETER, on=s3d.grid(HOLE_ROWS_Y, 1, HOLE_SPACING, on=y_end))