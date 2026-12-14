import sand3d as s3d

OUTER_RADIUS = 40
COVER_HEIGHT = 30
WALL_THICKNESS = 3
RIB_EXTENSION = 6
RIB_HEIGHT = 5
CHAMFER_DIST = 1
HOLE_DIAMETER = 4
SLOT_WIDTH = 6
SLOT_HEIGHT = 2
SLOT_DEPTH = WALL_THICKNESS + 0.5
VENT_SPACING = 5

INNER_RADIUS = OUTER_RADIUS - WALL_THICKNESS
BOSS_RADIUS = INNER_RADIUS - 5
BOSS_HEIGHT = 8
VENT_COUNT = 5

body = s3d.cylinder("cover", OUTER_RADIUS * 2, COVER_HEIGHT)
rib = s3d.at(s3d.cylinder("peripheral rib", (OUTER_RADIUS + RIB_EXTENSION) * 2, RIB_HEIGHT), z=COVER_HEIGHT - RIB_HEIGHT)
s3d.join(body, rib)

cavity = s3d.at(s3d.cylinder("cavity", INNER_RADIUS * 2, COVER_HEIGHT - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(body, cavity)
upper_cavity = s3d.at(s3d.cylinder("upper cavity", (OUTER_RADIUS + RIB_EXTENSION - WALL_THICKNESS) * 2, RIB_HEIGHT - WALL_THICKNESS), z=COVER_HEIGHT - RIB_HEIGHT)
s3d.cut(body, upper_cavity)

s3d.hole(body, HOLE_DIAMETER, on=s3d.grid(2, 1, 20, 0).move(y=0, z=COVER_HEIGHT - WALL_THICKNESS / 2))
vents = s3d.at(s3d.box("vent cutter", SLOT_DEPTH + WALL_THICKNESS, SLOT_HEIGHT, SLOT_WIDTH), on=s3d.grid(1, VENT_COUNT, 0, VENT_SPACING).move(x=OUTER_RADIUS - WALL_THICKNESS / 2, z=COVER_HEIGHT / 2))
s3d.cut(body, vents)

boss = s3d.at(s3d.cylinder("interior boss", BOSS_RADIUS * 2, BOSS_HEIGHT), z=WALL_THICKNESS)
s3d.join(body, boss)