import sand3d as s3d

GEAR_DEPTH = 8.0
GEAR_TEETH = 12
GEAR_MODULE = 1.6
SHAFT_RADIUS = 6.0
SHAFT_HEIGHT = 25.0
BOTTOM_BOSS_RADIUS = 4.0
BOTTOM_BOSS_DEPTH = 4.0
CROSS_HOLE_RADIUS = 4.0
CROSS_HOLE_CENTER_Z = 29.0
CROSS_HOLE_DEPTH = 12.0

gear = s3d.at(s3d.gear("Gear", GEAR_TEETH, GEAR_MODULE, GEAR_DEPTH), z=BOTTOM_BOSS_DEPTH)
shaft = s3d.at(s3d.cylinder("Shaft", 2 * SHAFT_RADIUS, SHAFT_HEIGHT), z=BOTTOM_BOSS_DEPTH + GEAR_DEPTH)
s3d.join(gear, shaft)
boss = s3d.cylinder("BottomBoss", 2 * BOTTOM_BOSS_RADIUS, BOTTOM_BOSS_DEPTH)
s3d.join(gear, boss)
cross_hole = s3d.transform(s3d.cylinder("CrossHoleTool", 2 * CROSS_HOLE_RADIUS, CROSS_HOLE_DEPTH), z=CROSS_HOLE_CENTER_Z, rx=90)
s3d.cut(gear, cross_hole)