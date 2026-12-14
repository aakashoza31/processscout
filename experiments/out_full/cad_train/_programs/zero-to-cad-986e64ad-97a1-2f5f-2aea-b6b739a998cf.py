import sand3d as s3d
import math

PLATE_LENGTH = 80.0
PLATE_WIDTH = 40.0
PLATE_THICKNESS = 6.0
BOSS_RADIUS = 8.0
BOSS_HEIGHT = 15.0
SLOT_LENGTH = 30.0
SLOT_WIDTH = 8.0
SLOT_OFFSET = 20.0
MOUNT_HOLE_DIA = 5.0
MOUNT_OFFSET_X = 12.0
MOUNT_OFFSET_Y = 12.0
RIB_WIDTH = 6.0
RIB_HEIGHT = 4.0
RIB_SPACING = 20.0
FILLET_RADIUS = 2.0
CHAMFER_DIST = 1.0
COUNTERSINK_DIA = 8.0
COUNTERSINK_ANGLE = 45.0

plate = s3d.at(s3d.extrude("Plate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH, chamfer=CHAMFER_DIST), PLATE_THICKNESS), z=RIB_HEIGHT)
boss_profile = [(0, 0), (BOSS_RADIUS - FILLET_RADIUS, 0), s3d.arc(center=(BOSS_RADIUS - FILLET_RADIUS, FILLET_RADIUS), r=FILLET_RADIUS, start=-90, end=0), (BOSS_RADIUS, BOSS_HEIGHT), (0, BOSS_HEIGHT)]
boss = s3d.at(s3d.revolve("Boss", boss_profile), z=RIB_HEIGHT)
s3d.join(plate, boss)

# The specified blind slot is above the boss and has no intersection.
mount_frames = s3d.grid(2, 2, PLATE_LENGTH - 2 * MOUNT_OFFSET_X, PLATE_WIDTH - 2 * MOUNT_OFFSET_Y)
s3d.hole(plate, MOUNT_HOLE_DIA, on=mount_frames)
s3d.hole(plate, MOUNT_HOLE_DIA, on=[s3d.Frame((-PLATE_LENGTH / 2 + MOUNT_OFFSET_X, -PLATE_WIDTH / 2 + MOUNT_OFFSET_Y, RIB_HEIGHT))], csk=(COUNTERSINK_DIA, COUNTERSINK_ANGLE))
rib_length = PLATE_WIDTH - 2 * MOUNT_OFFSET_Y
ribs = s3d.at(s3d.box("Rib", RIB_WIDTH, rib_length, RIB_HEIGHT), on=s3d.grid(3, 1, RIB_SPACING))
s3d.join(plate, ribs)