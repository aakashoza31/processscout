import sand3d as s3d

LEG_LENGTH = 70.0
LEG_THICKNESS = 15.0
WALL_THICKNESS = 3.0
BOSS_DIAMETER = 20.0
BOSS_HEIGHT = 30.0
HOLE_DIAMETER = 8.0
HOLE_COUNT = 3
HOLE_RADIUS_OFFSET = 5.0

outer = LEG_THICKNESS
hole_radius = outer - WALL_THICKNESS / 2 + HOLE_RADIUS_OFFSET
base_height = WALL_THICKNESS
shaft_height = LEG_LENGTH - WALL_THICKNESS
z_lift = BOSS_DIAMETER / 2 - WALL_THICKNESS / 2

base = s3d.at(s3d.cylinder("Bracket", outer * 2, base_height), y=outer / 2, z=z_lift)
shaft = s3d.at(s3d.cylinder("Shaft", WALL_THICKNESS * 2, shaft_height), z=base_height + z_lift, y=outer / 2)
s3d.join(base, shaft)
boss = s3d.at(s3d.cylinder("Boss", BOSS_DIAMETER, BOSS_HEIGHT), x=WALL_THICKNESS / 2, y=outer / 2, z=z_lift + WALL_THICKNESS / 2, rx=90)
s3d.join(base, boss)
s3d.hole(base, HOLE_DIAMETER, on=s3d.ring(HOLE_COUNT, hole_radius).move(y=outer / 2))