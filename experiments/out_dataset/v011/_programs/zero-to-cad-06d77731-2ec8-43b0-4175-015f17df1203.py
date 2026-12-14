import sand3d as s3d

CORNER_LEG_LENGTH = 60
CORNER_LEG_WIDTH = 30
FRAME_THICKNESS = 8
POCKET_LENGTH = 30
POCKET_WIDTH = 20
POCKET_DEPTH = 6
HOLE_DIAMETER = 3
HOLE_DEPTH = 5
HOLE_SPACING = 12
BOSS_WIDTH = 12
BOSS_HEIGHT = 12
BOSS_EXTRUDE = 2

frame = s3d.extrude("L_Frame", s3d.poly([(-30, -30), (30, -30), (30, 0), (0, 0), (0, 30), (-30, 30)]), FRAME_THICKNESS)
pocket_tool = s3d.at(s3d.box("Pocket_Cutter", POCKET_LENGTH, POCKET_WIDTH, POCKET_DEPTH + FRAME_THICKNESS + BOSS_EXTRUDE), x=-15, y=-15, z=FRAME_THICKNESS - POCKET_DEPTH / 2)
s3d.cut(frame, pocket_tool)
boss = s3d.at(s3d.box("Boss", BOSS_WIDTH, BOSS_HEIGHT, BOSS_EXTRUDE), x=15, y=-15, z=FRAME_THICKNESS)
s3d.join(frame, boss)
s3d.hole(frame, HOLE_DIAMETER, depth=HOLE_DEPTH, on=[(0, -15), (24, -15), (-15, 0), (-15, 12), (-15, 24)])
s3d.hole(frame, HOLE_DIAMETER, depth=HOLE_DEPTH, on=s3d.Frame((12, -15, FRAME_THICKNESS + BOSS_EXTRUDE)))