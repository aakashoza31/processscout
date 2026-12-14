import sand3d as s3d
import math
OUTER_RADIUS = 30.0
KNOB_LENGTH = 50.0
WALL_THICKNESS = 2.0
BOSS_RADIUS = 8.0
BOSS_HEIGHT = 15.0
CHAMFER_SIZE = 1.0
GRIP_SLOT_WIDTH = 4.0
GRIP_SLOT_DEPTH = 6.0
GRIP_SLOT_COUNT = 6
body = s3d.cylinder("body", OUTER_RADIUS * 2, KNOB_LENGTH)
side = s3d.at(s3d.box("side", OUTER_RADIUS * 2, WALL_THICKNESS, KNOB_LENGTH), y=OUTER_RADIUS + WALL_THICKNESS / 2)
s3d.join(body, side)
s3d.cut(body, s3d.at(s3d.cylinder("cavity", (OUTER_RADIUS - WALL_THICKNESS) * 2, KNOB_LENGTH - 2 * WALL_THICKNESS), z=WALL_THICKNESS))
boss = s3d.cylinder("boss", BOSS_RADIUS * 2, BOSS_HEIGHT - CHAMFER_SIZE)
tip = s3d.at(s3d.cone("boss_tip", BOSS_RADIUS * 2, CHAMFER_SIZE, d2=2 * (BOSS_RADIUS - CHAMFER_SIZE)), z=BOSS_HEIGHT - CHAMFER_SIZE)
s3d.join(body, boss, tip)
slot = s3d.at(s3d.box("slot", GRIP_SLOT_WIDTH, GRIP_SLOT_DEPTH, 2 * WALL_THICKNESS), z=KNOB_LENGTH - WALL_THICKNESS)
s3d.cut(body, s3d.at(slot, on=s3d.ring(GRIP_SLOT_COUNT, OUTER_RADIUS - WALL_THICKNESS / 2)))