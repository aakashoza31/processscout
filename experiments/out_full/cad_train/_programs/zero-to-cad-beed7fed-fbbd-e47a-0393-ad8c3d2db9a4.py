import sand3d as s3d
OVERALL_LENGTH = 80.0
OVERALL_WIDTH = 60.0
FRAME_HEIGHT = 20.0
WALL_THICKNESS = 4.0
RIB_WIDTH = 6.0
RIB_HEIGHT = 8.0
POCKET_LENGTH = 40.0
POCKET_WIDTH = 30.0
POCKET_DEPTH = 12.0
HOLE_DIAMETER = 8.0
HOLE_CLEARANCE = 8.1
HOLE_SPACING_X = 20.0
HOLE_SPACING_Y = 20.0
HOLES_X = 2
HOLES_Y = 2
CHAMFER_SIZE = 1.0
inner_length = OVERALL_LENGTH - 2 * WALL_THICKNESS
inner_width = OVERALL_WIDTH - 2 * WALL_THICKNESS
inner_height = FRAME_HEIGHT - 2 * WALL_THICKNESS
rib_x = OVERALL_LENGTH / 2 - WALL_THICKNESS - RIB_WIDTH / 2
frame = s3d.box("frame", OVERALL_LENGTH, OVERALL_WIDTH, FRAME_HEIGHT)
s3d.cut(frame, s3d.at(s3d.box("cavity", inner_length, inner_width, inner_height), z=WALL_THICKNESS))
ribs = s3d.at(s3d.box("ribs", RIB_WIDTH, inner_width, RIB_HEIGHT), x=rib_x, z=WALL_THICKNESS)
s3d.join(frame, ribs, s3d.transform(s3d.copy(ribs), mirror="x"))
s3d.cut(frame, s3d.at(s3d.box("pocket", POCKET_LENGTH, POCKET_WIDTH, POCKET_DEPTH), z=FRAME_HEIGHT - POCKET_DEPTH))
s3d.hole(frame, HOLE_CLEARANCE, depth=FRAME_HEIGHT + 2 * WALL_THICKNESS, on=s3d.grid(HOLES_X, HOLES_Y, HOLE_SPACING_X, HOLE_SPACING_Y))