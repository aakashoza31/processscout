import sand3d as s3d

WIDTH = 80.0
DEPTH = 30.0
BASE_HEIGHT = 8.0
CHAMFER = 0.5
BOSS_DIAMETER = 15.0
BOSS_HEIGHT = 6.0
BRACE_BASE = 30.0
BRACE_HEIGHT = 20.0
BRACE_THICKNESS = 8.0
HOLE_DIAMETER = 4.0
CS_DIA = 7.0
CS_ANGLE = 82.0
HOLE_OFFSET = 20.0
HOLE_SPACING = 25.0

base = s3d.extrude("base", s3d.rect(WIDTH, DEPTH, chamfer=CHAMFER), BASE_HEIGHT)
base = s3d.at(base, x=-2)
boss = s3d.at(s3d.cylinder("boss", BOSS_DIAMETER, BOSS_HEIGHT), x=-2, z=BASE_HEIGHT)
brace = s3d.extrude("brace", s3d.poly([(WIDTH / 2 - BRACE_THICKNESS / 2 - 2, DEPTH / 2), (WIDTH / 2 + BRACE_THICKNESS / 2 - 2, DEPTH / 2), (WIDTH / 2 - BRACE_THICKNESS / 2 - 2, DEPTH / 2 - BRACE_BASE)]), BRACE_THICKNESS)
base = s3d.join(base, boss, brace)
s3d.hole(base, HOLE_DIAMETER, depth=BASE_HEIGHT + BOSS_HEIGHT + BRACE_THICKNESS, csk=(CS_DIA, CS_ANGLE), on=[(-HOLE_OFFSET - 2, 0, 0), (-HOLE_OFFSET + HOLE_SPACING - 2, 0, 0), (-HOLE_OFFSET + 2 * HOLE_SPACING - 2, 0, 0)])