import sand3d as s3d

OUTER_DIAMETER = 36.0
BASE_THICKNESS = 2.0
RECESS_DIAMETER = 31.0
RECESS_DEPTH = 1.0
RIM_FILLET_RADIUS = 1.0
TOOTH_COUNT = 56
TOOTH_INNER_RADIUS = 16.55
TOOTH_OUTER_RADIUS = 18.8
TOOTH_INNER_HALF_WIDTH = 0.18
TOOTH_OUTER_HALF_WIDTH = 0.48
TOOTH_CUT_DEPTH = BASE_THICKNESS + 2.0
LETTER_HEIGHT = 0.6
LARGE_TEXT_SIZE = 6.0
SMALL_TEXT_SIZE = 3.0

coin = s3d.cylinder("Coin", OUTER_DIAMETER, BASE_THICKNESS)
s3d.fillet(coin, RIM_FILLET_RADIUS, edges=("top", "bottom"))
s3d.pocket(coin, s3d.circle(RECESS_DIAMETER), depth=RECESS_DEPTH, on=coin.face("top"))
tooth_profile = s3d.poly([(TOOTH_INNER_RADIUS, -TOOTH_INNER_HALF_WIDTH), (TOOTH_INNER_RADIUS, TOOTH_INNER_HALF_WIDTH), (TOOTH_OUTER_RADIUS, TOOTH_OUTER_HALF_WIDTH), (TOOTH_OUTER_RADIUS, -TOOTH_OUTER_HALF_WIDTH)])
tooth = s3d.extrude("tooth cutter", tooth_profile, TOOTH_CUT_DEPTH)
tooth = s3d.at(tooth, z=-1.0)
s3d.cut(coin, s3d.at(tooth, on=s3d.ring(TOOTH_COUNT, 0)))

def raised_text(body, size, x, y):
    letters = s3d.extrude(body, s3d.text(body, size), LETTER_HEIGHT)
    return s3d.at(letters, x=x, y=y, z=BASE_THICKNESS - RECESS_DEPTH)

s3d.join(coin, raised_text("1/2", LARGE_TEXT_SIZE, 0.0, -1.0), raised_text("HOUR GAME", SMALL_TEXT_SIZE, 0.0, 5.2))