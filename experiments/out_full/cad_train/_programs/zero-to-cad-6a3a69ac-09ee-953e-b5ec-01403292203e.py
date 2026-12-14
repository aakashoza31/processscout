import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 30.0
BASE_THICKNESS = 5.0
CLIP_LENGTH = 25.0
CLIP_THICKNESS = 2.5
CLIP_HEIGHT = 8.0
WIRE_ENTRY_DIAMETER = 4.0
BOSS_DIAMETER = 15.0
BOSS_HEIGHT = 6.0
EDGE_CHAMFER = 0.3

base = s3d.box("Base", BASE_LENGTH, BASE_WIDTH, BASE_THICKNESS)
clip = s3d.at(s3d.box("Clip", CLIP_LENGTH, CLIP_THICKNESS, CLIP_HEIGHT), x=CLIP_LENGTH / 2, z=BASE_THICKNESS)
s3d.hole(clip, WIRE_ENTRY_DIAMETER, on=s3d.Frame((0, 0, CLIP_HEIGHT / 2), normal=(0, 1, 0)))
boss = s3d.at(s3d.cylinder("Boss", BOSS_DIAMETER, BOSS_HEIGHT), z=BASE_THICKNESS + BOSS_HEIGHT / 2)
s3d.chamfer(boss, EDGE_CHAMFER, edges=["top", "bottom"], angle=45)
s3d.join(base, clip, boss)