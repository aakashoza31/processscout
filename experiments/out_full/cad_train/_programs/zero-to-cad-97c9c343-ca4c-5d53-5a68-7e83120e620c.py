import sand3d as s3d

COVER_DIAMETER = 80
COVER_THICKNESS = 5
RIM_WIDTH = 5
RIM_HEIGHT = 1.5
CHAMFER_SIZE = 0.5
VENT_DIAMETER = 3
VENT_SPACING = 8
VENT_ROWS = 5
VENT_COLS = 9
MOUNT_HOLE_DIAMETER = 4
MOUNT_OFFSET = 20

outer_radius = COVER_DIAMETER / 2
inner_radius = outer_radius - RIM_WIDTH
cutter_depth = COVER_THICKNESS + RIM_HEIGHT + CHAMFER_SIZE * 2
base = s3d.cylinder("cover", COVER_DIAMETER, COVER_THICKNESS)
rim = s3d.tube("rim", COVER_DIAMETER, 2 * inner_radius, RIM_HEIGHT)
rim = s3d.at(rim, z=COVER_THICKNESS)
s3d.join(base, rim)
boss = s3d.box("boss", RIM_WIDTH * 2, RIM_WIDTH * 2, COVER_THICKNESS * 0.6)
boss = s3d.at(boss, z=0)
s3d.join(base, boss)
s3d.chamfer(base, CHAMFER_SIZE, angle=1)
s3d.hole(base, VENT_DIAMETER, on=s3d.grid(VENT_COLS, VENT_ROWS, VENT_SPACING, VENT_SPACING))
s3d.hole(base, MOUNT_HOLE_DIAMETER, on=s3d.grid(2, 2, 2 * MOUNT_OFFSET, 2 * MOUNT_OFFSET))