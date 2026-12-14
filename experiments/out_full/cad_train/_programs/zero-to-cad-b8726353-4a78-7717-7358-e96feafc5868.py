import sand3d as s3d

PLATE_WIDTH = 60.0
PLATE_LENGTH = 80.0
PLATE_THICKNESS = 5.0
ARM_WIDTH = 15.0
ARM_LENGTH = 50.0
RIB_HEIGHT = 6.0
RIB_DEPTH = 8.0
RIB_SPACING = 8.0
HOLE_DIA = 4.0
HOLE_PITCH_X = 20.0
HOLE_PITCH_Y = 20.0
HOLE_COLS = 2
HOLE_ROWS = 3
CHAMFER = 0.8

half_width = PLATE_WIDTH / 2
half_length = PLATE_LENGTH / 2
arm_start_y = half_length - ARM_LENGTH
rib_center_x = half_width + ARM_WIDTH + RIB_DEPTH / 2
rib_start_y = arm_start_y + RIB_SPACING / 2
rib_count = 4
x_shift = (half_width + ARM_WIDTH + RIB_DEPTH - half_width) / 2

plate = s3d.extrude("plate", s3d.poly([
    (-half_width + CHAMFER - x_shift, -half_length),
    (half_width - CHAMFER - x_shift, -half_length),
    (half_width - x_shift, -half_length + CHAMFER),
    (half_width - x_shift, arm_start_y - CHAMFER),
    (half_width + CHAMFER - x_shift, arm_start_y),
    (half_width + ARM_WIDTH - CHAMFER - x_shift, arm_start_y),
    (half_width + ARM_WIDTH - x_shift, arm_start_y + CHAMFER),
    (half_width + ARM_WIDTH - x_shift, half_length - CHAMFER),
    (half_width + ARM_WIDTH - CHAMFER - x_shift, half_length),
    (-half_width + CHAMFER - x_shift, half_length),
    (-half_width - x_shift, half_length - CHAMFER),
    (-half_width - x_shift, -half_length + CHAMFER),
]), PLATE_THICKNESS)
s3d.hole(plate, HOLE_DIA, on=s3d.grid(HOLE_COLS, HOLE_ROWS, HOLE_PITCH_X, HOLE_PITCH_Y))
rib_frames = s3d.grid(1, rib_count, 0, RIB_HEIGHT + RIB_SPACING).move(x=rib_center_x - x_shift, y=rib_start_y + (rib_count - 1) * (RIB_HEIGHT + RIB_SPACING) / 2)
ribs = s3d.at(s3d.box("rib", RIB_DEPTH, RIB_HEIGHT, PLATE_THICKNESS), on=rib_frames, z=-PLATE_THICKNESS / 2)
s3d.join(plate, ribs)
s3d.transform(plate, z=PLATE_THICKNESS / 2)