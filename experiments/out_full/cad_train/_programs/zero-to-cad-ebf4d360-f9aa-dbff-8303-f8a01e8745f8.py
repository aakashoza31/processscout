import sand3d as s3d
import math

FLANGE_WIDTH = 80.0
FLANGE_HEIGHT = 60.0
FLANGE_THICKNESS = 10.0
CORNER_CHAMFER = 1.0
BOSS_DIAMETER = 30.0
HOLE_DIAMETER = 6.0
HOLE_PITCH = 15.0
HOLE_ROWS = 4
HOLE_COLS = 5
MOUNT_HOLE_DIAMETER = 5.0
MOUNT_OFFSET = 8.0
RIB_THICKNESS = 4.0
RIB_HEIGHT = 2.0
RIB_SPACING = 20.0

base = s3d.extrude("flange", s3d.rect(FLANGE_WIDTH, FLANGE_HEIGHT, chamfer=CORNER_CHAMFER), FLANGE_THICKNESS)
boss = s3d.cylinder("boss", BOSS_DIAMETER, FLANGE_THICKNESS)
s3d.join(base, boss)
rib_x = s3d.extrude("rib_x", s3d.rect(RIB_THICKNESS, FLANGE_WIDTH, chamfer=CORNER_CHAMFER), RIB_HEIGHT)
rib_x = s3d.at(rib_x, on=s3d.grid(3, 1, RIB_SPACING))
rib_y = s3d.extrude("rib_y", s3d.rect(FLANGE_HEIGHT, RIB_THICKNESS, chamfer=CORNER_CHAMFER), RIB_HEIGHT)
rib_y = s3d.at(rib_y, on=s3d.grid(2, 1, RIB_SPACING).turn(rz=90))
s3d.join(base, rib_x, rib_y)
mount = s3d.grid(2, 2, FLANGE_WIDTH - 2 * MOUNT_OFFSET, FLANGE_HEIGHT - 2 * MOUNT_OFFSET)
s3d.hole(base, MOUNT_HOLE_DIAMETER, on=mount)
for row in range(HOLE_ROWS):
    y = (row - (HOLE_ROWS - 1) / 2) * HOLE_PITCH * math.sqrt(3) / 2
    shift = (row % 2) * HOLE_PITCH / 2
    frames = s3d.grid(HOLE_COLS, 1, HOLE_PITCH).move(x=shift, y=y)
    s3d.hole(base, HOLE_DIAMETER, on=frames)
