import sand3d as s3d

BODY_LENGTH = 80.0
OUTER_RADIUS = 25.0
WALL_THICKNESS = 4.0
INNER_RADIUS = OUTER_RADIUS - WALL_THICKNESS
RIM_CHAMFER = 2.0
SET_SCREW_HOLE_DIA = 5.0
SET_SCREW_HOLE_DEPTH = 6.0
INLET_PORT_DIA = 12.0
OUTLET_PORT_DIA = 14.0
INLET_OFFSET = 30.0
OUTLET_OFFSET = 55.0
MOUNTING_HOLE_DIA = 6.0
MOUNTING_HOLE_SPACING = 60.0
BOSS_RADIUS_OFFSET = 0.5
BOSS_LENGTH = 30.0

boss_radius = INNER_RADIUS + WALL_THICKNESS * BOSS_RADIUS_OFFSET
boss_bottom = BODY_LENGTH / 2 - BOSS_LENGTH / 2
body = s3d.cylinder("body", 2 * OUTER_RADIUS, BODY_LENGTH)
s3d.chamfer(body, RIM_CHAMFER, angle=45)
s3d.hole(body, 2 * INNER_RADIUS, depth=BODY_LENGTH)
boss = s3d.at(s3d.cylinder("boss", 2 * boss_radius, BOSS_LENGTH), z=boss_bottom)
s3d.join(body, boss)
s3d.hole(body, INLET_PORT_DIA, on=s3d.Frame((0, 0, INLET_OFFSET), normal=(0, 1, 0)))
s3d.hole(body, OUTLET_PORT_DIA, on=s3d.Frame((0, 0, OUTLET_OFFSET), normal=(0, 1, 0)))
s3d.hole(body, SET_SCREW_HOLE_DIA, depth=SET_SCREW_HOLE_DEPTH, on=s3d.Frame((0, OUTER_RADIUS, BODY_LENGTH / 2), normal=(0, 1, 0)))