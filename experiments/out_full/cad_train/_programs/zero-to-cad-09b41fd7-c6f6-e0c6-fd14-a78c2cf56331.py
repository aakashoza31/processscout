import sand3d as s3d

WIDTH = 80.0
HEIGHT = 60.0
THICKNESS = 12.0
WALL_THICKNESS = 2.0
VENT_SLOT_WIDTH = 4.0
VENT_SLOT_HEIGHT = 10.0
VENT_SPACING = 6.0
VENT_COUNT = 5
TOP_FILLET_RADIUS = 0.8
CENTRAL_HOLE_DIAMETER = 12.0
CENTRAL_HOLE_DEPTH = 8.0
MOUNT_HOLE_DIAMETER = 4.0
MOUNT_HOLE_OFFSET = 10.0

housing = s3d.extrude("WallMountHousing", s3d.rect(WIDTH, HEIGHT, r=TOP_FILLET_RADIUS), THICKNESS)
interior = s3d.at(s3d.box("InteriorCutter", WIDTH - 2 * WALL_THICKNESS, HEIGHT - 2 * WALL_THICKNESS, THICKNESS + WALL_THICKNESS), z=-WALL_THICKNESS / 2)
s3d.cut(housing, interior)
vents = s3d.at(s3d.box("VentCutter", VENT_SLOT_WIDTH, WALL_THICKNESS * 2, VENT_SLOT_HEIGHT), on=s3d.grid(VENT_COUNT, 1, VENT_SPACING), y=HEIGHT / 2 - WALL_THICKNESS / 2, z=THICKNESS - VENT_SLOT_HEIGHT)
s3d.cut(housing, vents)
mount_tool = s3d.cylinder("MountHoleCutter", MOUNT_HOLE_DIAMETER, WALL_THICKNESS * 2)
mounts = s3d.at(mount_tool, on=s3d.grid(2, 1, WIDTH - 2 * MOUNT_HOLE_OFFSET).move(y=-HEIGHT / 2, z=THICKNESS / 2), y=WALL_THICKNESS, rx=90)
s3d.cut(housing, mounts)