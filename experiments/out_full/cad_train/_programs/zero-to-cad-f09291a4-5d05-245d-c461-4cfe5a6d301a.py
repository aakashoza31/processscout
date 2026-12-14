import sand3d as s3d
CHANNEL_LENGTH = 80.0
WEB_THICKNESS = 6.0
FLANGE_WIDTH = 30.0
FLANGE_THICKNESS = 8.0
OUTER_HEIGHT = 22.0
BOSS_DIAMETER = 12.0
POCKET_DIAMETER = 20.0
BOSS_RECESS_DEPTH = 6.0
CHAMFER_DIST = 2.0
HOLE_DIAMETER = 5.0
HOLE_SPACING = 20.0
BOSS_HEIGHT = BOSS_RECESS_DEPTH - 0.5
CUTTER_EXTRA = 2.0
CUTTER_DEPTH = WEB_THICKNESS + FLANGE_WIDTH + CUTTER_EXTRA
base = s3d.at(s3d.box("web", WEB_THICKNESS, CHANNEL_LENGTH, OUTER_HEIGHT), x=-15)
top = s3d.at(s3d.box("top flange", FLANGE_WIDTH, CHANNEL_LENGTH, FLANGE_THICKNESS), x=0, z=14)
bottom = s3d.at(s3d.box("bottom flange", FLANGE_WIDTH, CHANNEL_LENGTH, FLANGE_THICKNESS), x=0, z=0)
s3d.join(base, top, bottom)
hole_frames_top = s3d.grid(1, 2, 0, HOLE_SPACING).move(x=0, z=18).turn(rx=0, ry=90)
hole_frames_bottom = s3d.grid(1, 2, 0, HOLE_SPACING).move(x=0, z=4).turn(rx=0, ry=90)
s3d.hole(base, HOLE_DIAMETER, depth=CUTTER_DEPTH, on=hole_frames_top + hole_frames_bottom)
face = s3d.Frame((18, 0, 18), normal=(1, 0, 0))
s3d.hole(base, POCKET_DIAMETER, depth=BOSS_RECESS_DEPTH, on=face)
boss = s3d.at(s3d.cylinder("boss", BOSS_DIAMETER, BOSS_HEIGHT), x=12.5, y=0, z=18, ry=90)
s3d.join(base, boss)