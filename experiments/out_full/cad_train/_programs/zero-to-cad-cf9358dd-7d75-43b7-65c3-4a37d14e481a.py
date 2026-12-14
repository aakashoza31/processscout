import sand3d as s3d

BRACKET_LENGTH = 80.0
BRACKET_WIDTH = 40.0
BASE_THICKNESS = 10.0
WALL_THICKNESS = 1.5
HOLE_DIAMETER = 4.0
HOLE_OFFSET = 6.0
SENSOR_SLOT_LENGTH = 30.0
SENSOR_SLOT_WIDTH = 15.0
GUSSET_HEIGHT = 12.0
GUSSET_THICKNESS = 5.0
EDGE_CHAMFER = 0.5
SLOT_REMAINING_THICKNESS = 0.2

hx = BRACKET_LENGTH / 2 - HOLE_OFFSET
hy = BRACKET_WIDTH / 2 - HOLE_OFFSET
cavity_width = BRACKET_WIDTH - 2 * WALL_THICKNESS
cavity_length = BRACKET_LENGTH - 2 * WALL_THICKNESS
boss_radius = HOLE_DIAMETER / 2 + WALL_THICKNESS
boss_height = BASE_THICKNESS - WALL_THICKNESS

part = s3d.box("SensorBracket", BRACKET_LENGTH, BRACKET_WIDTH, BASE_THICKNESS)
s3d.chamfer(part, EDGE_CHAMFER, angle=89.0, edges="side")
cavity = s3d.at(s3d.box("Cavity", cavity_length, cavity_width, BASE_THICKNESS - WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(part, cavity)

boss = s3d.at(s3d.cylinder("Mounting collar", boss_radius * 2, boss_height), z=WALL_THICKNESS)
bosses = s3d.at(boss, on=s3d.grid(2, 2, 2 * hx, 2 * hy))
s3d.join(part, bosses)
s3d.hole(part, HOLE_DIAMETER, on=s3d.grid(2, 2, 2 * hx, 2 * hy))

gusset = s3d.box("Gusset", GUSSET_THICKNESS, GUSSET_HEIGHT, WALL_THICKNESS + 0.1)
s3d.join(part, gusset)