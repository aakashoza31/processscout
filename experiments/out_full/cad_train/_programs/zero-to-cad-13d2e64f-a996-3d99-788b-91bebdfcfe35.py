import sand3d as s3d
CHUTE_LENGTH = 80.0
CHUTE_WIDTH = 60.0
CHUTE_HEIGHT = 30.0
WALL_THICKNESS = 4.0
NOTCH_WIDTH = 20.0
NOTCH_DEPTH = 6.0
BOSS_DIAMETER = 15.0
BOSS_HEIGHT = 12.0
CLEARANCE_HOLE_DIAMETER = 4.0
HOLE_SPACING = 12.0
CHAMFER_SIZE = 1.0
base = s3d.extrude("Base", s3d.poly([(-30, -2), (30, -2), (30, 2), (10, 2), (10, 8), (-10, 8), (-10, 2), (-30, 2)], chamfer=CHAMFER_SIZE), CHUTE_LENGTH)
boss = s3d.at(s3d.cylinder("Boss", BOSS_DIAMETER, BOSS_HEIGHT), x=0, y=0, z=0)
s3d.join(base, boss)
s3d.hole(base, CLEARANCE_HOLE_DIAMETER, depth=BOSS_HEIGHT + WALL_THICKNESS, on=s3d.grid(2, 2, HOLE_SPACING, HOLE_SPACING))