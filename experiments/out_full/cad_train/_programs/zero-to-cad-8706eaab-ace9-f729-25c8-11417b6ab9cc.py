import sand3d as s3d

FRAME_LENGTH = 80.0
FRAME_WIDTH = 60.0
FRAME_HEIGHT = 15.0
WALL_THICKNESS = 3.0
CORNER_CHAMFER = 2.0
OPENING_MARGIN = 5.0
MOUNT_HOLE_DIAMETER = 5.0
MOUNT_HOLE_OFFSET_X = 15.0
MOUNT_HOLE_OFFSET_Y = 12.0
RIB_WIDTH = 2.0
RIB_HEIGHT = 5.0
RIB_SPACING = 10.0

opening_length = FRAME_LENGTH - 2 * (WALL_THICKNESS + OPENING_MARGIN)
opening_width = FRAME_WIDTH - 2 * (WALL_THICKNESS + OPENING_MARGIN)
rib_count = int((FRAME_WIDTH - 2 * WALL_THICKNESS) // (RIB_WIDTH + RIB_SPACING))
rib_pitch = RIB_WIDTH + RIB_SPACING
bbox_shift = -(FRAME_LENGTH - 2 * WALL_THICKNESS) / 4

frame = s3d.at(s3d.box("frame", FRAME_LENGTH, FRAME_WIDTH, FRAME_HEIGHT), x=bbox_shift)
cavity = s3d.at(s3d.box("cavity", FRAME_LENGTH - 2 * WALL_THICKNESS, FRAME_WIDTH - 2 * WALL_THICKNESS, FRAME_HEIGHT - 2 * WALL_THICKNESS), x=bbox_shift, z=WALL_THICKNESS)
s3d.cut(frame, cavity)
s3d.chamfer(frame, CORNER_CHAMFER, edges="side", angle=45)
opening = s3d.at(s3d.box("opening", opening_length, opening_width, FRAME_HEIGHT + 2), x=bbox_shift, z=-1)
s3d.cut(frame, opening)
ribs = s3d.at(s3d.box("rib", FRAME_LENGTH - 2 * WALL_THICKNESS, RIB_WIDTH, FRAME_HEIGHT - WALL_THICKNESS), on=s3d.grid(1, rib_count, 0, rib_pitch).move(y=-3), x=FRAME_LENGTH / 2 + bbox_shift, z=WALL_THICKNESS)
s3d.join(frame, ribs)