import sand3d as s3d
OUTER_DIAMETER = 80.0
WALL_THICKNESS = 3.0
CLIP_LENGTH = 30.0
BOSS_HEIGHT = 10.0
BOSS_RADIUS = 12.0
CLEARANCE_HOLE_DIAMETER = 6.0
SLOT_WIDTH = 4.0
SLOT_HEIGHT = 8.0
outer_radius = OUTER_DIAMETER / 2
inner_radius = outer_radius - WALL_THICKNESS
total_height = CLIP_LENGTH + BOSS_HEIGHT
body = s3d.cylinder("Clip", OUTER_DIAMETER, total_height)
cavity = s3d.at(s3d.cylinder("cavity tool", 2 * inner_radius, CLIP_LENGTH + WALL_THICKNESS), z=-WALL_THICKNESS / 2)
s3d.cut(body, cavity)
recess = s3d.at(s3d.cylinder("boss recess tool", 2 * BOSS_RADIUS, BOSS_HEIGHT + WALL_THICKNESS), z=CLIP_LENGTH)
s3d.cut(body, recess)
slot = s3d.at(s3d.box("wall slot tool", SLOT_WIDTH, WALL_THICKNESS * 2, SLOT_HEIGHT), x=outer_radius - WALL_THICKNESS / 2, y=-WALL_THICKNESS, z=CLIP_LENGTH / 2 - SLOT_HEIGHT / 2)
s3d.cut(body, slot)