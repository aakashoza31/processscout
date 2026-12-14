import sand3d as s3d
LENGTH = 80.0
WIDTH = 40.0
HEIGHT = 20.0
CLEAR_LEN = 60.0
CLEAR_W = 30.0
CLEAR_DEPTH = 12.0
BOSS_LEN = 40.0
BOSS_W = 20.0
BOSS_H = 4.0
SLOT_LEN = 30.0
SLOT_W = 3.0
SLOT_SPACING = 8.0
SLOT_COUNT = 3
CHAMFER_DIST = 0.8
base_top = HEIGHT / 2
cavity_floor = base_top - CLEAR_DEPTH
boss_bottom = cavity_floor - BOSS_H
cutter_extra = 1.0
part = s3d.at(s3d.box("Part", LENGTH, WIDTH, HEIGHT), z=-HEIGHT / 2)
profile = s3d.poly([(-CLEAR_LEN / 2, -CLEAR_W / 2), (CLEAR_LEN / 2, -CLEAR_W / 2), (CLEAR_LEN / 2, -CLEAR_W / 4), (BOSS_LEN / 2, -CLEAR_W / 4), (BOSS_LEN / 2, CLEAR_W / 4), (CLEAR_LEN / 2, CLEAR_W / 4), (CLEAR_LEN / 2, CLEAR_W / 2), (-CLEAR_LEN / 2, CLEAR_W / 2)])
pocket_tool = s3d.at(s3d.extrude("PocketTool", profile, CLEAR_DEPTH + cutter_extra), z=cavity_floor)
s3d.cut(part, pocket_tool)
boss = s3d.at(s3d.box("Boss", BOSS_LEN, BOSS_W, BOSS_H), z=boss_bottom)
s3d.chamfer(boss, CHAMFER_DIST)
s3d.join(part, boss)
slot_tool = s3d.at(s3d.box("SlotTool", SLOT_LEN, SLOT_W, BOSS_H + cutter_extra), z=boss_bottom - cutter_extra / 2)
s3d.cut(part, s3d.at(slot_tool, on=s3d.grid(SLOT_COUNT, 1, SLOT_SPACING)))