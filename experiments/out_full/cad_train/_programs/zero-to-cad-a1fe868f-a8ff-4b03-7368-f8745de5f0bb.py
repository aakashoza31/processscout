import sand3d as s3d
OUTER_LENGTH = 70.0
OUTER_WIDTH = 40.0
OUTER_HEIGHT = 20.0
WALL_THICKNESS = 2.0
RIB_LENGTH = 30.0
RIB_WIDTH = 20.0
RIB_HEIGHT = 2.0
MOUNT_HOLE_DIAMETER = 3.0
MOUNT_HOLE_SPACING_X = 20.0
MOUNT_HOLE_SPACING_Y = 10.0
MOUNT_ROWS = 2
MOUNT_COLS = 2
VENT_SLOT_WIDTH = 6.0
VENT_SLOT_HEIGHT = 2.0
VENT_COUNT = 4
VENT_SPACING = 4.0
CHAMFER_SIZE = 0.5
body = s3d.box("Enclosure", OUTER_LENGTH, OUTER_WIDTH, OUTER_HEIGHT)
cavity = s3d.at(s3d.box("Cavity cutter", OUTER_LENGTH - 2 * WALL_THICKNESS, OUTER_WIDTH - 2 * WALL_THICKNESS, OUTER_HEIGHT), z=-WALL_THICKNESS)
s3d.cut(body, cavity)
rib = s3d.at(s3d.box("Interior rib", RIB_LENGTH, RIB_WIDTH, RIB_HEIGHT), z=WALL_THICKNESS)
s3d.join(body, rib)
vent_depth = OUTER_HEIGHT - 2 * WALL_THICKNESS
vent = s3d.extrude("Vent cutter", s3d.rect(VENT_SLOT_WIDTH, VENT_SLOT_HEIGHT), vent_depth)
vent_frames = s3d.grid(VENT_COUNT, 1, VENT_SLOT_WIDTH + VENT_SPACING, 0, on=s3d.Frame((OUTER_LENGTH / 2 - vent_depth, 0, OUTER_HEIGHT / 2), normal=(1, 0, 0), up=(0, 0, 1)))
s3d.cut(body, s3d.at(vent, on=vent_frames))
s3d.chamfer(body, CHAMFER_SIZE, angle=30)