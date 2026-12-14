import sand3d as s3d

KNOB_LENGTH = 70
KNOB_HEIGHT = 15
BASE_THICKNESS = 3.0
WALL_THICKNESS = 0.4
SLOT_WIDTH = 2.0
SLOT_LENGTH = 12.0
BOSS_DIAMETER = 12.0
BOSS_HEIGHT = 8.0
CHAMFER_SIZE = 0.5
RIB_THICKNESS = 2.0
RIB_HEIGHT = 2.0

slot_offset = KNOB_LENGTH / 2 - 15
rib_length = BOSS_DIAMETER + 4
overlap = BASE_THICKNESS * 0.001
cutter_extra = BASE_THICKNESS * 0.1

base = s3d.extrude("knob", s3d.rect(KNOB_LENGTH, KNOB_HEIGHT), BASE_THICKNESS)
slot_tool = s3d.extrude("slot cutter", s3d.rect(SLOT_WIDTH, SLOT_LENGTH), BASE_THICKNESS + cutter_extra)
slot_tool = s3d.at(slot_tool, on=s3d.grid(2, 1, 2 * slot_offset), z=-overlap)
s3d.cut(base, slot_tool)
boss = s3d.cylinder("boss", BOSS_DIAMETER, BOSS_HEIGHT)
s3d.chamfer(boss, CHAMFER_SIZE, edges="top")
boss = s3d.at(boss, z=BASE_THICKNESS)
s3d.join(base, boss)
first_rib = s3d.extrude("first rib", s3d.rect(rib_length, RIB_THICKNESS), RIB_HEIGHT + overlap)
first_rib = s3d.at(first_rib, z=BASE_THICKNESS + BOSS_HEIGHT - overlap)
second_rib = s3d.extrude("second rib", s3d.rect(RIB_THICKNESS, rib_length), RIB_HEIGHT + overlap)
second_rib = s3d.at(second_rib, z=BASE_THICKNESS + BOSS_HEIGHT + RIB_HEIGHT - overlap)
s3d.join(base, [first_rib, second_rib])