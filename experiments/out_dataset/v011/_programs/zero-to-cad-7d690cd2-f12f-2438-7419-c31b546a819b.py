import sand3d as s3d

BRACKET_WIDTH = 60.0
BRACKET_HEIGHT = 30.0
BRACKET_THICKNESS = 8.0
SLOT_WIDTH = 12.0
SLOT_HEIGHT = 6.0
SLOT_OFFSET_Y = -5.0
BOSS_RADIUS = 6.0
BOSS_HEIGHT = 12.0
BOSS_OFFSET_X = 20.0
HOLE_DIAMETER = 5.0
CHAMFER_DISTANCE = 1.0
FILLET_RADIUS = 1.0
RIB_THICKNESS = 4.0
RIB_WIDTH = 30.0
RIB_HEIGHT = 6.0

slot_extrusion_depth = BRACKET_THICKNESS + 0.1
hole_extrusion_depth = BOSS_HEIGHT + 1.0
boss_center_x = BOSS_OFFSET_X - BRACKET_WIDTH / 2
hole_start_z = BRACKET_HEIGHT + BOSS_HEIGHT / 2

plate = s3d.box("base_plate", BRACKET_WIDTH, BRACKET_THICKNESS, BRACKET_HEIGHT)
rib = s3d.box("rib", RIB_WIDTH, RIB_THICKNESS, RIB_HEIGHT)
rib = s3d.at(rib, x=-BRACKET_WIDTH / 2 + RIB_WIDTH / 2)
s3d.join(plate, rib)
boss = s3d.cylinder("boss", BOSS_RADIUS * 2, BOSS_HEIGHT)
boss = s3d.at(boss, x=boss_center_x, z=BRACKET_HEIGHT)
s3d.join(plate, boss)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.Frame((boss_center_x, 0, BRACKET_HEIGHT + BOSS_HEIGHT)), depth=BRACKET_HEIGHT + BOSS_HEIGHT - hole_start_z)
s3d.chamfer(plate, CHAMFER_DISTANCE, angle=30)