import sand3d as s3d

WIDTH = 80.0
HEIGHT = 60.0
THICKNESS = 3.0
FRAME_WIDTH = 5.0
FILLET_RADIUS = 2.0
HOLE_DIAMETER = 4.0
CSK_DIAMETER = 8.0
CSK_ANGLE = 90
HOLE_OFFSET = 10.0
FLANGE_LENGTH = 20.0
FLANGE_WIDTH = 5.0

inner_width = WIDTH - 2 * FRAME_WIDTH
inner_height = HEIGHT - 2 * FRAME_WIDTH
x_off = WIDTH / 2 - HOLE_OFFSET
y_off = HEIGHT / 2 - HOLE_OFFSET
frame = s3d.extrude("Fan guard frame", s3d.rect(WIDTH, HEIGHT, r=FILLET_RADIUS), THICKNESS)
s3d.pocket(frame, s3d.rect(inner_width, inner_height, r=FILLET_RADIUS), depth=THICKNESS)
flange = s3d.at(s3d.box("Flange", FLANGE_WIDTH, FLANGE_LENGTH, THICKNESS), y=-(HEIGHT / 2 + FLANGE_LENGTH / 2), z=0)
s3d.join(frame, flange)
s3d.hole(frame, HOLE_DIAMETER, on=s3d.grid(2, 2, 2 * x_off, 2 * y_off).move(y=0), csk=(CSK_DIAMETER, CSK_ANGLE))