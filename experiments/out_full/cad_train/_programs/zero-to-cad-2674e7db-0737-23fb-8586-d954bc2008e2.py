import sand3d as s3d

COVER_LENGTH = 80
COVER_WIDTH = 60
COVER_THICKNESS = 8
WALL_THICKNESS = 2
SENSOR_CUTOUT_WIDTH = 20
SENSOR_CUTOUT_HEIGHT = 12
SENSOR_CUTOUT_DEPTH = WALL_THICKNESS + 1
CHAMFER_DIST = 0.5
MOUNT_HOLE_DIAMETER = 4
MOUNT_HOLE_SPACING = 30
RIB_HEIGHT = 3
RIB_WIDTH = 4
RIB_SPACING = 10
VENT_HOLE_DIAMETER = 2
VENT_ROWS = 3
VENT_COLS = 5
VENT_SPACING = 6

cover = s3d.box("Cover", COVER_LENGTH, COVER_WIDTH, COVER_THICKNESS)
cavity = s3d.box("Inner cavity", COVER_LENGTH - 2 * WALL_THICKNESS, COVER_WIDTH - 2 * WALL_THICKNESS, COVER_THICKNESS - 2 * WALL_THICKNESS)
s3d.cut(cover, cavity)
sensor = s3d.at(s3d.box("Sensor cutout", SENSOR_CUTOUT_WIDTH, SENSOR_CUTOUT_DEPTH, SENSOR_CUTOUT_HEIGHT), y=COVER_WIDTH / 2 - WALL_THICKNESS / 2, z=-SENSOR_CUTOUT_HEIGHT / 2)
s3d.cut(cover, sensor)
s3d.chamfer(cover, CHAMFER_DIST, angle=30)
s3d.hole(cover, MOUNT_HOLE_DIAMETER, on=s3d.grid(2, 2, MOUNT_HOLE_SPACING, MOUNT_HOLE_SPACING))
rib_count = int((COVER_WIDTH - 2 * WALL_THICKNESS) // RIB_SPACING) + 1
rib_frames = s3d.grid(1, rib_count, 0, RIB_SPACING).move(y=-3, z=COVER_THICKNESS - RIB_HEIGHT)
ribs = s3d.at(s3d.box("Rib", RIB_WIDTH, RIB_HEIGHT, RIB_HEIGHT), on=rib_frames)
s3d.join(cover, ribs)
wall = s3d.Frame((0, COVER_WIDTH / 2, 0), normal=(0, -1, 0), up=(0, 0, 1))
vent_frames = s3d.grid(VENT_COLS, VENT_ROWS, VENT_SPACING, VENT_SPACING, on=wall)
s3d.hole(cover, VENT_HOLE_DIAMETER, on=vent_frames)
s3d.soften(cover, 0.3, angle=30)