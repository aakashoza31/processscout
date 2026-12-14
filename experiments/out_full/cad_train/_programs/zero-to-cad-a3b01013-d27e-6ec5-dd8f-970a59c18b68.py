import sand3d as s3d

OUTER_RADIUS = 40
INNER_RADIUS = 30
THICKNESS = 10
KEY_WIDTH = 5
KEY_DEPTH = 8
KEY_OFFSET = 2
FILLET_RADIUS = 2
CHAMFER_DISTANCE = 0.5
MOUNTING_HOLE_DIA = 4
MOUNTING_HOLE_COUNT = 4
BOSS_RADIUS = 6
BOSS_HEIGHT = 5
RELIEF_RADIUS = 3

key_center_x = INNER_RADIUS + KEY_OFFSET + KEY_DEPTH / 2
hole_spacing = OUTER_RADIUS - CHAMFER_DISTANCE - 1
boss_center_x = INNER_RADIUS - RELIEF_RADIUS - 2
cutter_extra = THICKNESS + BOSS_HEIGHT + 2

body = s3d.at(s3d.cylinder("Annular part", 2 * OUTER_RADIUS, THICKNESS), z=5)
s3d.hole(body, 2 * INNER_RADIUS)
s3d.fillet(body, FILLET_RADIUS, edges="all")
key = s3d.at(s3d.box("Keyway", KEY_WIDTH, KEY_DEPTH, cutter_extra), x=key_center_x, z=1.5)
s3d.cut(body, key)
boss = s3d.at(s3d.cylinder("Underside boss", 2 * BOSS_RADIUS, BOSS_HEIGHT), x=boss_center_x, z=0)
s3d.join(body, boss)
relief = s3d.at(s3d.cylinder("Relief", 2 * RELIEF_RADIUS, THICKNESS / 2), x=boss_center_x, z=0)
s3d.cut(body, relief)