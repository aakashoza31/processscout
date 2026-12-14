import sand3d as s3d

BUTTON_WIDTH = 60.0
BUTTON_DEPTH = 25.0
BASE_THICKNESS = 8.0
SLOT_LENGTH = 30.0
SLOT_WIDTH = 10.0
RIB_WIDTH = 5.0
RIB_THICKNESS = 8.0
RIB_SPACING = 4.0
BOSS_RADIUS = 6.0
BOSS_HEIGHT = 6.0
FILLET_RADIUS = 1.0

rib_offset = SLOT_LENGTH / 2 + RIB_SPACING + RIB_WIDTH / 2
base = s3d.box("base", BUTTON_WIDTH, BUTTON_DEPTH, BASE_THICKNESS)
s3d.hole(base, SLOT_WIDTH, on=(0, 0), depth=BASE_THICKNESS)
# Replace the round hole with the source's rectangular through-slot.
slot = s3d.extrude("slot cutter", s3d.rect(SLOT_LENGTH, SLOT_WIDTH), BASE_THICKNESS * 3, both=True)
s3d.cut(base, slot)
ribs = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_THICKNESS, BASE_THICKNESS), on=s3d.grid(2, 1, rib_offset * 2), z=BASE_THICKNESS)
s3d.join(base, ribs)
boss = s3d.at(s3d.cylinder("boss", BOSS_RADIUS * 2, BOSS_HEIGHT), z=BASE_THICKNESS)
s3d.join(base, boss)
s3d.fillet(base, FILLET_RADIUS, edges="top")