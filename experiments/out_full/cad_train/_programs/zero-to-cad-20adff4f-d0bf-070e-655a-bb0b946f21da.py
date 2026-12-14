import sand3d as s3d
import math

PANEL_LENGTH = 100.0
BASE_WIDTH = 60.0
MID_WIDTH = 80.0
PANEL_HEIGHT = 30.0
SECTION_COUNT = 6
HEIGHT_STEP = PANEL_HEIGHT / (SECTION_COUNT - 1)
CHAMFER_DIST = 1.0
MOUNT_BOSS_DIA = 5.0
MOUNT_BOSS_HEIGHT = 4.0
MOUNT_HOLE_DIA = 2.5
MOUNT_OFFSET_X = 10.0
MOUNT_OFFSET_Y = 10.0

sections = [s3d.at(s3d.rect(BASE_WIDTH + (MID_WIDTH - BASE_WIDTH) * math.sin(math.pi * i / (SECTION_COUNT - 1)), PANEL_LENGTH), z=i * HEIGHT_STEP) for i in range(SECTION_COUNT)]
panel = s3d.loft("panel", *sections)
s3d.chamfer(panel, CHAMFER_DIST, angle=20.0)
x_pos = BASE_WIDTH / 2 - MOUNT_OFFSET_X
y_pos = PANEL_LENGTH / 2 - MOUNT_OFFSET_Y
mounts = s3d.grid(2, 2, 2 * x_pos, 2 * y_pos)
boss = s3d.cylinder("boss", MOUNT_BOSS_DIA, MOUNT_BOSS_HEIGHT)
s3d.join(panel, s3d.at(boss, on=mounts))
s3d.hole(panel, MOUNT_HOLE_DIA, on=mounts, depth=MOUNT_BOSS_HEIGHT + 2.0)