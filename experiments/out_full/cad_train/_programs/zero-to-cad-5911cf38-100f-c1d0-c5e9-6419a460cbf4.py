import sand3d as s3d

LEG_HEIGHT = 50.0
LEG_WIDTH = 30.0
LEG_THICKNESS = 8.0
BOSS_RADIUS = 6.0
BOSS_LENGTH = 20.0
THREAD_HOLE_DIAMETER = 4.0
FILLET_RADIUS = 2.0

BASE_RADIUS = LEG_THICKNESS + LEG_WIDTH
POST_HEIGHT = LEG_HEIGHT - LEG_THICKNESS
CUTTER_EXTRA_DEPTH = LEG_THICKNESS + BOSS_LENGTH

bracket = s3d.cylinder("Bracket", 2 * BASE_RADIUS, LEG_THICKNESS)
post = s3d.at(s3d.cylinder("Post", 2 * LEG_THICKNESS, POST_HEIGHT), z=LEG_THICKNESS)
s3d.join(bracket, post)
boss_center_x = LEG_THICKNESS + LEG_WIDTH - BOSS_RADIUS
boss_frame = s3d.Frame((boss_center_x, 0, LEG_THICKNESS / 2), normal=(0, -1, 0), up=(0, 0, 1))
boss = s3d.at(s3d.cylinder("Boss", 2 * BOSS_RADIUS, BOSS_LENGTH), on=boss_frame)
s3d.join(bracket, boss)
hole_frame = s3d.Frame((BASE_RADIUS, 0, LEG_THICKNESS / 2), normal=(-1, 0, 0), up=(0, 0, 1))
s3d.hole(bracket, THREAD_HOLE_DIAMETER, depth=CUTTER_EXTRA_DEPTH, on=hole_frame)
s3d.chamfer(bracket, FILLET_RADIUS, angle=30)