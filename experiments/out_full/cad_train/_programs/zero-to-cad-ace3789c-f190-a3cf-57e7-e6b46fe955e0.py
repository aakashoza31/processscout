import sand3d as s3d
import math

BLOCK_WIDTH = 70.0
BLOCK_HEIGHT = 50.0
BLOCK_THICKNESS = 8.0
SLOT_BAR_THICKNESS = 5.0
SLOT_SPAN = 20.0
SLOT_DIAG_HEIGHT = 30.0
FILLET_RADIUS = 4.0

base = s3d.extrude("Base", s3d.rect(BLOCK_WIDTH, BLOCK_HEIGHT, r=FILLET_RADIUS), BLOCK_THICKNESS)
bar_offset = SLOT_DIAG_HEIGHT / 2 + SLOT_BAR_THICKNESS / 2
diag_len = math.sqrt(SLOT_SPAN**2 + SLOT_DIAG_HEIGHT**2)
angle_deg = math.degrees(math.atan(SLOT_DIAG_HEIGHT / SLOT_SPAN))
slot = s3d.extrude("slot", s3d.rect(SLOT_SPAN, SLOT_BAR_THICKNESS), BLOCK_THICKNESS + 2)
bottom = s3d.at(s3d.copy(slot), x=0, y=-bar_offset, z=-1)
top = s3d.at(s3d.copy(slot), x=0, y=bar_offset, z=-1)
diagonal = s3d.at(slot, x=0, y=0, z=-1, rz=angle_deg)
s3d.cut(base, bottom, top, diagonal)