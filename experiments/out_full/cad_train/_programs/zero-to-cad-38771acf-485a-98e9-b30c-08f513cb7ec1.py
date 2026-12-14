import sand3d as s3d

PLATE_LENGTH = 80
PLATE_WIDTH = 40
PLATE_THICKNESS = 8
BOSS_LENGTH = 30
BOSS_WIDTH = 20
BOSS_HEIGHT = 6
SPOT_WELD_DIAMETER = 2
SPOT_WELD_HEIGHT = 1
CHAMFER_DIST = 1

base = s3d.extrude("Base", s3d.rect(PLATE_LENGTH, PLATE_WIDTH, chamfer=CHAMFER_DIST), PLATE_THICKNESS)
boss = s3d.at(s3d.extrude("Boss", s3d.rect(BOSS_LENGTH, BOSS_WIDTH, chamfer=CHAMFER_DIST), BOSS_HEIGHT), z=PLATE_THICKNESS)
s3d.join(base, boss)
weld_frames = [s3d.Frame((-14, -8, PLATE_THICKNESS + BOSS_HEIGHT)), s3d.Frame((14, -8, PLATE_THICKNESS + BOSS_HEIGHT)), s3d.Frame((-14, 8, PLATE_THICKNESS + BOSS_HEIGHT)), s3d.Frame((14, 8, PLATE_THICKNESS + BOSS_HEIGHT))]
welds = s3d.at(s3d.cylinder("Spot weld", SPOT_WELD_DIAMETER, SPOT_WELD_HEIGHT), on=weld_frames)
s3d.join(base, welds)