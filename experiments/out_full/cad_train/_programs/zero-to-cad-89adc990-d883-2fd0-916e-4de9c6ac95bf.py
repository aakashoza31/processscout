import sand3d as s3d
import math

PLATE_LENGTH = 100.0
PLATE_WIDTH = 80.0
PLATE_THICKNESS = 5.0
BOSS_RADIUS = 15.0
BOSS_HEIGHT = 8.0
COUNTERSINK_DIAMETER = 8.0
COUNTERSINK_ANGLE = 45.0
FILLET_RADIUS = 0.5
CHAMFER_SIZE = 1.0
MOUNT_HOLE_DIAMETER = 6.0
MOUNT_HOLE_OFFSET = 10.0
RIB_WIDTH = 6.0
RIB_THICKNESS = 4.0
RIB_HEIGHT = 6.0
RIB_OFFSET = 5.0

plate = s3d.box("result", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS)
s3d.chamfer(plate, CHAMFER_SIZE, angle=45)
boss = s3d.at(s3d.cylinder("boss", BOSS_RADIUS * 2, BOSS_HEIGHT), z=BOSS_HEIGHT / 2)
s3d.join(plate, boss)

rib_distance = BOSS_RADIUS + RIB_OFFSET
rib = s3d.box("rib", RIB_WIDTH, RIB_THICKNESS, RIB_HEIGHT)
ribs = [
    s3d.at(s3d.copy(rib), x=rib_distance, z=PLATE_THICKNESS),
    s3d.at(s3d.copy(rib), x=-rib_distance, z=PLATE_THICKNESS),
    s3d.at(s3d.copy(rib), y=rib_distance, z=PLATE_THICKNESS),
    s3d.at(rib, y=-rib_distance, z=PLATE_THICKNESS),
]
s3d.join(plate, ribs)

s3d.hole(plate, COUNTERSINK_DIAMETER, csk=(BOSS_RADIUS * 2 + 5, COUNTERSINK_ANGLE), on=(0, 0))

corner_x = PLATE_LENGTH / 2 - MOUNT_HOLE_OFFSET
corner_y = PLATE_WIDTH / 2 - MOUNT_HOLE_OFFSET
mounts = [
    (corner_x, corner_y),
    (-corner_x, corner_y),
    (-corner_x, -corner_y),
    (corner_x, -corner_y),
]
s3d.hole(plate, MOUNT_HOLE_DIAMETER, on=mounts)
