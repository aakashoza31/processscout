import sand3d as s3d

LEFT_X = 0.65
RIGHT_X = 55.78
WEB_TOP_X = 38.9
WEB_TOP_Y = 68.84
BOSS_TOP_X = 39.17
BOSS_TOP_Y = 69.59
BOSS_RADIUS = 15.0
HOLE_RADIUS = 10.0
THICKNESS = 7.5
POCKET_DEPTH = 2.5
WEB_INNER_LEFT_X = 9.15
WEB_INNER_RIGHT_X = 49.41
WEB_INNER_BASE_Y = 5.0
WEB_INNER_TOP_X = 37.08
WEB_INNER_TOP_Y = 55.27

# Centered source sketch vertices, translated by the XY bounding-box centre (28.2149, 34.7945) and rounded to 0.01 mm.
PLATE_OUTLINE = [(-27.56, -34.79), (27.57, -34.79), (10.68, 34.04)]
RECESS_OUTLINE = [(-18.41, -29.79), (21.85, -29.79), (9.52, 20.47)]
# Boss frames use the same centering translation and 0.01 mm rounding as those named sketch point lists.
BOSS_FRAMES = [s3d.Frame((-27.56, -34.79, 0)), s3d.Frame((27.57, -34.79, 0)), s3d.Frame((10.96, 34.79, 0))]

plate = s3d.extrude("plate", s3d.poly(PLATE_OUTLINE), THICKNESS)
bosses = s3d.at(s3d.cylinder("boss", BOSS_RADIUS * 2, THICKNESS), on=BOSS_FRAMES)
s3d.join(plate, bosses)
s3d.pocket(plate, s3d.poly(RECESS_OUTLINE), depth=POCKET_DEPTH, on=plate.face("top"))
s3d.hole(plate, HOLE_RADIUS * 2, on=BOSS_FRAMES)