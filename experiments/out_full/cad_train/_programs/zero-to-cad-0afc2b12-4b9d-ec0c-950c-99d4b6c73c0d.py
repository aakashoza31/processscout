import sand3d as s3d

BASE_WIDTH = 80.0
BASE_DEPTH = 80.0
BASE_THICKNESS = 8.0
PLATFORM_SIZE = 60.0
PLATFORM_HEIGHT = 12.0
CHAMFER_BOTTOM = 1.0
CHAMFER_PLATFORM = 2.0
HOLE_DIAMETER = 6.0
SLOT_WIDTH = 50.0
SLOT_DEPTH = 10.0
SLOT_CUT_DEPTH = 5.0
SLOT_CHAMFER = 0.5

base = s3d.extrude("base", s3d.rect(BASE_WIDTH, BASE_DEPTH, chamfer=CHAMFER_BOTTOM), BASE_THICKNESS)
platform = s3d.extrude("platform", s3d.rect(PLATFORM_SIZE, PLATFORM_SIZE), PLATFORM_HEIGHT)
s3d.chamfer(platform, CHAMFER_PLATFORM, edges="top")
s3d.at(platform, z=BASE_THICKNESS)
s3d.join(base, platform)
s3d.hole(base, HOLE_DIAMETER, on=[(0.0, 0.0), (-25.0, -25.0), (-25.0, 25.0), (25.0, -25.0), (25.0, 25.0), (0.0, -30.0), (0.0, 30.0)])
slot = s3d.at(s3d.box("slot", SLOT_WIDTH, SLOT_DEPTH, SLOT_CUT_DEPTH), z=BASE_THICKNESS + PLATFORM_HEIGHT - SLOT_CUT_DEPTH)
s3d.cut(base, slot)
mouth = s3d.at(s3d.box("slot mouth", SLOT_WIDTH + 2 * SLOT_CHAMFER, SLOT_DEPTH + 2 * SLOT_CHAMFER, SLOT_CHAMFER), z=BASE_THICKNESS + PLATFORM_HEIGHT - SLOT_CHAMFER)
s3d.cut(base, mouth)