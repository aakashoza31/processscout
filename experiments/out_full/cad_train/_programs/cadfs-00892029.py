import sand3d as s3d

OUTER_WIDTH = 96.2
OUTER_HEIGHT = 96.2
BORDER_WIDTH = 10.0
BASE_THICKNESS = 2.46
RAISED_BORDER_HEIGHT = 3.0
SMALL_HOLE_DIAMETER = 4.0
MOUNT_HOLE_DIAMETER = 6.35
SQUARE_SIZE = 8.89
INNER_WIDTH = OUTER_WIDTH - 2 * BORDER_WIDTH
INNER_HEIGHT = OUTER_HEIGHT - 2 * BORDER_WIDTH
TOTAL_HEIGHT = BASE_THICKNESS + RAISED_BORDER_HEIGHT

plate = s3d.box("plate", OUTER_WIDTH, OUTER_HEIGHT, BASE_THICKNESS)
rim_left = s3d.at(s3d.box("rim_left", BORDER_WIDTH, OUTER_HEIGHT, RAISED_BORDER_HEIGHT), x=-(OUTER_WIDTH-BORDER_WIDTH)/2, z=BASE_THICKNESS)
rim_right = s3d.at(s3d.box("rim_right", BORDER_WIDTH, OUTER_HEIGHT, RAISED_BORDER_HEIGHT), x=(OUTER_WIDTH-BORDER_WIDTH)/2, z=BASE_THICKNESS)
rim_bottom = s3d.at(s3d.box("rim_bottom", INNER_WIDTH, BORDER_WIDTH, RAISED_BORDER_HEIGHT), y=-(OUTER_HEIGHT-BORDER_WIDTH)/2, z=BASE_THICKNESS)
rim_top = s3d.at(s3d.box("rim_top", INNER_WIDTH, BORDER_WIDTH, RAISED_BORDER_HEIGHT), y=(OUTER_HEIGHT-BORDER_WIDTH)/2, z=BASE_THICKNESS)
s3d.join(plate, rim_left, rim_right, rim_bottom, rim_top)

small_frames = [(-43.1, 43.1), (43.1, 43.1), (-43.1, -43.1), (43.1, -43.1)]
mount_frames = [(-34.3, 34.3), (34.3, 34.3), (34.3, -34.3), (-34.3, -34.3)]
s3d.hole(plate, SMALL_HOLE_DIAMETER, on=small_frames)
s3d.hole(plate, MOUNT_HOLE_DIAMETER, on=mount_frames)

# Six measured square-opening centers recentered from the sketch, in millimetres.
square_centers = [(6.99, 20.96), (3.35, 2.54), (15.47, -15.75), (27.31, 26.95), (22.86, -1.91), (32.39, -15.88)]
for x, y in square_centers:
    s3d.hole(plate, SQUARE_SIZE, on=[(x, y)])