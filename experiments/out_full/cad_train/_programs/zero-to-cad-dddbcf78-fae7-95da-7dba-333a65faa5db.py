import sand3d as s3d
import math

JAW_LENGTH = 80
JAW_HEIGHT = 30
JAW_BASE_WIDTH = 30
JAW_DRAFT_ANGLE = -5
BOSS_DIAMETER = 15
BOSS_HEIGHT = 10
FILLET_RADIUS = 2
MOUNT_HOLE_DIAMETER = 5
MOUNT_HOLE_SPACING = 50
SLOT_WIDTH = 10
SLOT_DEPTH = 5

jaw = s3d.extrude("Jaw", s3d.rect(JAW_LENGTH, JAW_BASE_WIDTH), JAW_HEIGHT, taper=JAW_DRAFT_ANGLE)
boss = s3d.at(s3d.cylinder("Boss", BOSS_DIAMETER, BOSS_HEIGHT), z=JAW_HEIGHT)
s3d.join(jaw, boss)
s3d.fillet(jaw, FILLET_RADIUS, edges="all")
s3d.hole(jaw, MOUNT_HOLE_DIAMETER, on=[(0, -JAW_BASE_WIDTH / 2 + 5), (0, JAW_BASE_WIDTH / 2 - 5)])
slot = s3d.box("Slot cutter", JAW_LENGTH - 20, SLOT_DEPTH + 2 * FILLET_RADIUS, SLOT_WIDTH)
slot = s3d.at(slot, y=-JAW_BASE_WIDTH / 2 + SLOT_DEPTH / 2, z=JAW_HEIGHT / 2, rx=90)
s3d.cut(jaw, slot)