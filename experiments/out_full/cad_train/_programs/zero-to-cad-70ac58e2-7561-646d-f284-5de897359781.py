import sand3d as s3d

COUPLER_DIAMETER = 30.0
COUPLER_LENGTH = 50.0
FLANGE_WIDTH = 70.0
FLANGE_THICKNESS = 10.0
BORE_DIAMETER = 12.0
TAP_DIAMETER = 6.0
TAP_DEPTH = 8.0
HOLE_SPACING_X = 30.0
HOLE_SPACING_Y = 30.0
HOLE_COUNT_X = 2
HOLE_COUNT_Y = 2
CHAMFER_SIZE = 0.5
BOSS_DIAMETER = 15.0
BOSS_HEIGHT = 12.0

body = s3d.cylinder("Coupler", COUPLER_DIAMETER, COUPLER_LENGTH)
flange = s3d.at(s3d.cylinder("Flange", FLANGE_WIDTH, FLANGE_THICKNESS), z=COUPLER_LENGTH)
s3d.join(body, flange)
profile = s3d.cone("Inner taper", CHAMFER_SIZE / 1000, COUPLER_LENGTH + FLANGE_THICKNESS + 4 * CHAMFER_SIZE, d2=COUPLER_DIAMETER)
s3d.cut(body, profile)
s3d.hole(body, BORE_DIAMETER, on=s3d.Frame((0, 0, 0), normal=(0, 1, 0), up=(0, 0, 1)))
s3d.hole(body, TAP_DIAMETER, depth=TAP_DEPTH, on=s3d.grid(HOLE_COUNT_X, HOLE_COUNT_Y, HOLE_SPACING_X, HOLE_SPACING_Y).move(z=COUPLER_LENGTH + FLANGE_THICKNESS))
boss_offset = FLANGE_WIDTH / 2 - BOSS_DIAMETER / 2 - 5
boss = s3d.at(s3d.cylinder("Boss", BOSS_DIAMETER, BOSS_HEIGHT), x=boss_offset, z=COUPLER_LENGTH + FLANGE_THICKNESS)
s3d.join(body, boss)
s3d.chamfer(body, CHAMFER_SIZE, edges="top")