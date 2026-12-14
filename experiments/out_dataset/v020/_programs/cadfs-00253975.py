import sand3d as s3d

BASE_HALF = 21.15
CORNER_CHAMFER = 5.0
BASE_HEIGHT = 34.0
HOLE_OFFSET = 15.5
HOLE_RADIUS = 1.25
BOSS_RADIUS = 11.0
BOSS_HEIGHT = 2.0
SHAFT_RADIUS = 2.5
SHAFT_HEIGHT = 20.0
SHAFT_SLOT_DEPTH = 18.0
SHAFT_SLOT_FLAT_Y = 2.0
SHAFT_SLOT_HALF_WIDTH = 1.5
LUG_HALF_WIDTH = 8.0
LUG_HEIGHT = 11.0
LUG_PROJECTION = 6.5

body = s3d.extrude("Base", s3d.polygon(4, BASE_HALF * 2), BASE_HEIGHT)
# Replace the square profile with the clipped-corner outline.
s3d.delete(body)
body = s3d.extrude("Base", s3d.poly([(-BASE_HALF + CORNER_CHAMFER, -BASE_HALF), (BASE_HALF - CORNER_CHAMFER, -BASE_HALF), (BASE_HALF, -BASE_HALF + CORNER_CHAMFER), (BASE_HALF, BASE_HALF - CORNER_CHAMFER), (BASE_HALF - CORNER_CHAMFER, BASE_HALF), (-BASE_HALF + CORNER_CHAMFER, BASE_HALF), (-BASE_HALF, BASE_HALF - CORNER_CHAMFER), (-BASE_HALF, -BASE_HALF + CORNER_CHAMFER)]), BASE_HEIGHT)
s3d.hole(body, HOLE_RADIUS * 2, on=s3d.grid(2, 2, HOLE_OFFSET * 2, HOLE_OFFSET * 2))
boss = s3d.at(s3d.cylinder("Boss", BOSS_RADIUS * 2, BOSS_HEIGHT), z=BASE_HEIGHT)
s3d.join(body, boss)
shaft_bottom = BASE_HEIGHT + BOSS_HEIGHT
shaft = s3d.at(s3d.cylinder("Shaft", SHAFT_RADIUS * 2, SHAFT_HEIGHT), z=shaft_bottom)
s3d.join(body, shaft)
slot = s3d.at(s3d.extrude("ShaftSlot", s3d.slot(SHAFT_SLOT_HALF_WIDTH * 2, SHAFT_RADIUS * 2), SHAFT_SLOT_DEPTH + 1), y=SHAFT_SLOT_FLAT_Y, z=shaft_bottom + SHAFT_HEIGHT - SHAFT_SLOT_DEPTH)
s3d.cut(body, slot)
lug = s3d.at(s3d.box("SideLug", LUG_HALF_WIDTH * 2, LUG_PROJECTION, LUG_HEIGHT), y=BASE_HALF + LUG_PROJECTION / 2, z=0)
s3d.join(body, lug)
s3d.chamfer(body, 0.5, angle=35)
