import sand3d as s3d
import math
OUTER_RADIUS = 45.0
PLATE_THICKNESS = 3.0
BOSS_RADIUS = 10.0
BOSS_HEIGHT = 8.0
CENTRAL_HOLE_DIA = 6.0
COLLAR_EXTRA_RADIUS = 2.0
COLLAR_HEIGHT = 2.0
RIM_WIDTH = 5.0
RIM_HEIGHT = 2.0
SLOT_WIDTH = 4.0
SLOT_OFFSET = 0.5
NUM_SLOTS = 8
CHAMFER_DIST = 0.8
HOLE_RADIUS = 2.0
HOLE_DISTANCE = 20.0
HOLE_COUNT = 4
MOUNT_WIDTH = 12.0
MOUNT_HEIGHT = 8.0
MOUNT_THICKNESS = 3.0
MOUNT_OFFSET_X = 20.0
MOUNT_OFFSET_Y = 0.0
SLOT_LENGTH = OUTER_RADIUS - (BOSS_RADIUS + SLOT_OFFSET)

plate = s3d.cylinder("Impeller", OUTER_RADIUS * 2, PLATE_THICKNESS)
rim = s3d.tube("Rim", (OUTER_RADIUS + RIM_WIDTH) * 2, OUTER_RADIUS * 2, RIM_HEIGHT)
s3d.at(rim, z=0)
s3d.join(plate, rim)
boss = s3d.cylinder("Boss", BOSS_RADIUS * 2, BOSS_HEIGHT)
s3d.join(plate, s3d.at(boss, z=0))
collar = s3d.cylinder("Collar", (BOSS_RADIUS + COLLAR_EXTRA_RADIUS) * 2, COLLAR_HEIGHT)
s3d.join(plate, s3d.at(collar, z=BOSS_HEIGHT-COLLAR_HEIGHT))
slots = s3d.at(s3d.box("Slot", SLOT_LENGTH, SLOT_WIDTH, PLATE_THICKNESS + 0.01), x=BOSS_RADIUS+SLOT_OFFSET+SLOT_LENGTH/2, y=SLOT_WIDTH/2, on=s3d.ring(NUM_SLOTS, 0))
# Ring placement around the hub, with each rectangular cutter based at a common local offset.
s3d.cut(plate, slots)
s3d.hole(plate, HOLE_RADIUS*2, on=s3d.ring(HOLE_COUNT, HOLE_DISTANCE))
s3d.hole(plate, CENTRAL_HOLE_DIA)
mount = s3d.extrude("Mount", s3d.rect(MOUNT_WIDTH, MOUNT_HEIGHT, chamfer=CHAMFER_DIST), MOUNT_THICKNESS)
s3d.at(mount, x=MOUNT_OFFSET_X)
s3d.join(plate, mount)