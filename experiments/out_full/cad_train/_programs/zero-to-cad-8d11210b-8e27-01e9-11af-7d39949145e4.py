import sand3d as s3d
import math

COVER_LENGTH = 80.0
COVER_WIDTH = 60.0
COVER_HEIGHT = 20.0
WALL_THICKNESS = 3.0
CHAMFER_SIZE = 4.0
RIB_HEIGHT = 5.0
RIB_WIDTH = 40.0
RIB_THICKNESS = 2.0
MOUNT_HOLE_DIA = 4.0
MOUNT_HOLE_OFFSET = 10.0
SLOT_WIDTH = 5.0
SLOT_LENGTH = 20.0
BOSS_RADIUS = 5.0
BOSS_HEIGHT = 6.0

inner_length = COVER_LENGTH - 2 * WALL_THICKNESS
inner_width = COVER_WIDTH - 2 * WALL_THICKNESS
inner_chamfer = max(0.0, CHAMFER_SIZE - WALL_THICKNESS * math.sqrt(2))
x_center = -COVER_LENGTH / 2 + WALL_THICKNESS + RIB_WIDTH / 2
y_center = -COVER_WIDTH / 2 + WALL_THICKNESS + RIB_THICKNESS / 2

cover = s3d.extrude("Cover", s3d.rect(COVER_LENGTH, COVER_WIDTH, chamfer=CHAMFER_SIZE), COVER_HEIGHT)
s3d.pocket(cover, s3d.rect(inner_length, inner_width, chamfer=inner_chamfer), depth=COVER_HEIGHT - 2 * WALL_THICKNESS, on=cover.face("top").offset(-WALL_THICKNESS))
s3d.hole(cover, MOUNT_HOLE_DIA, on=(MOUNT_HOLE_OFFSET, MOUNT_HOLE_OFFSET))
slot_tool = s3d.box("Slot cutter", COVER_HEIGHT + 2 * WALL_THICKNESS, SLOT_WIDTH, SLOT_LENGTH)
slot_tool = s3d.at(slot_tool, x=COVER_LENGTH / 2 - COVER_HEIGHT / 2, y=0, z=0)
s3d.cut(cover, slot_tool)
rib = s3d.box("Rib", RIB_WIDTH, RIB_THICKNESS, RIB_HEIGHT)
rib = s3d.at(rib, x=x_center, y=y_center, z=WALL_THICKNESS)
boss = s3d.cylinder("Boss", 2 * BOSS_RADIUS, BOSS_HEIGHT)
boss = s3d.at(boss, z=WALL_THICKNESS)
s3d.join(cover, rib, boss)