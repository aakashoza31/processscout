import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 60.0
BASE_THICKNESS = 5.0
FRAME_OUTER_LENGTH = 70.0
FRAME_OUTER_WIDTH = 50.0
FRAME_HEIGHT = 8.0
FRAME_INNER_LENGTH = 60.0
FRAME_INNER_WIDTH = 40.0
HOLE_DIAMETER = 4.0
HOLE_OFFSET = 5.0
NUM_HOLES_PER_SIDE = 4
CHAMFER_SIZE = 0.5

base = s3d.extrude("base", s3d.rect(BASE_LENGTH, BASE_WIDTH, chamfer=CHAMFER_SIZE), BASE_THICKNESS)
outer = s3d.at(s3d.extrude("frame", s3d.rect(FRAME_OUTER_LENGTH, FRAME_OUTER_WIDTH, chamfer=CHAMFER_SIZE), FRAME_HEIGHT), z=BASE_THICKNESS)
s3d.join(base, outer)
opening = s3d.at(s3d.extrude("opening tool", s3d.rect(FRAME_INNER_LENGTH, FRAME_INNER_WIDTH, chamfer=CHAMFER_SIZE), 2 * BASE_THICKNESS + 2 * FRAME_HEIGHT), z=BASE_THICKNESS)
s3d.cut(base, opening)
right_x = FRAME_OUTER_LENGTH / 2 - (FRAME_OUTER_LENGTH - FRAME_INNER_LENGTH) / 4
side_spacing = (FRAME_OUTER_WIDTH - 2 * HOLE_OFFSET) / (NUM_HOLES_PER_SIDE - 1)
end_spacing = (FRAME_OUTER_LENGTH - 2 * HOLE_OFFSET) / (NUM_HOLES_PER_SIDE - 1)
s3d.hole(base, HOLE_DIAMETER, on=s3d.grid(1, NUM_HOLES_PER_SIDE, 0, side_spacing).move(x=right_x))
s3d.hole(base, HOLE_DIAMETER, on=s3d.grid(1, NUM_HOLES_PER_SIDE, 0, side_spacing).move(x=-right_x))
rail_y = FRAME_OUTER_WIDTH / 2 - (FRAME_OUTER_WIDTH - FRAME_INNER_WIDTH) / 4
s3d.hole(base, HOLE_DIAMETER, on=s3d.grid(NUM_HOLES_PER_SIDE, 1, end_spacing).move(y=rail_y))
s3d.hole(base, HOLE_DIAMETER, on=s3d.grid(NUM_HOLES_PER_SIDE, 1, end_spacing).move(y=-rail_y))