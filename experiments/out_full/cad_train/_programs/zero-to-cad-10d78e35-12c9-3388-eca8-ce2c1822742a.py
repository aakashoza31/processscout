import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 60.0
BASE_THICKNESS = 5.0
FRAME_OUTER_LENGTH = 70.0
FRAME_OUTER_WIDTH = 50.0
FRAME_HEIGHT = 12.0
FRAME_WALL_THICKNESS = 4.0
POCKET_LENGTH = 40.0
POCKET_WIDTH = 30.0
POCKET_DEPTH = 8.0
HOLE_DIAMETER = 3.0
HOLE_SPACING_WITHIN_GROUP = 12.0
GROUP_SPACING_X = 30.0
CHAMFER_DIST = 0.5

base = s3d.extrude("Part", s3d.rect(BASE_LENGTH, BASE_WIDTH, chamfer=CHAMFER_DIST), BASE_THICKNESS)
frame = s3d.extrude("Frame", s3d.rect(FRAME_OUTER_LENGTH, FRAME_OUTER_WIDTH), FRAME_HEIGHT)
frame = s3d.at(frame, z=BASE_THICKNESS)
s3d.join(base, frame)
inner_length = FRAME_OUTER_LENGTH - 2 * FRAME_WALL_THICKNESS
inner_width = FRAME_OUTER_WIDTH - 2 * FRAME_WALL_THICKNESS
cutter_height = FRAME_HEIGHT + BASE_THICKNESS + FRAME_HEIGHT
cavity = s3d.extrude("Frame cavity", s3d.rect(inner_length, inner_width), cutter_height)
cavity = s3d.at(cavity, z=BASE_THICKNESS - cutter_height + FRAME_HEIGHT)
s3d.cut(base, cavity)
s3d.hole(base, HOLE_DIAMETER, depth=BASE_THICKNESS + FRAME_HEIGHT, on=s3d.grid(3, 3, GROUP_SPACING_X, HOLE_SPACING_WITHIN_GROUP))