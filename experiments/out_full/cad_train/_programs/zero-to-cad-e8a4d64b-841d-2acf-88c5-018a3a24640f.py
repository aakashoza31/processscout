import sand3d as s3d
import math

BASE_SIZE = 80.0
BASE_THICKNESS = 5.0
BOSS_DIAMETER = 30.0
BOSS_HEIGHT = 8.0
VENT_DIAMETER = 5.0
VENT_SPACING = 12.0
CHAMFER_DISTANCE = 2.0
MOUNT_HOLE_DIAMETER = 8.0
MOUNT_HOLE_OFFSET = 10.0
CLEARANCE_TO_BOSS = 3.0

plate = s3d.extrude("plate", s3d.rect(BASE_SIZE, BASE_SIZE, chamfer=CHAMFER_DISTANCE), BASE_THICKNESS)
s3d.hole(plate, MOUNT_HOLE_DIAMETER, on=s3d.grid(2, 2, BASE_SIZE - 2 * MOUNT_HOLE_OFFSET, BASE_SIZE - 2 * MOUNT_HOLE_OFFSET))
# The triangular vent field is represented as a close regular grid outside the boss clearance.
vents = s3d.grid(7, 7, VENT_SPACING, VENT_SPACING, stagger=True).move(x=-3 * VENT_SPACING, y=-3 * VENT_SPACING)
s3d.hole(plate, VENT_DIAMETER, on=vents)
boss = s3d.at(s3d.cylinder("boss", BOSS_DIAMETER, BOSS_HEIGHT), z=BASE_THICKNESS)
s3d.join(plate, boss)