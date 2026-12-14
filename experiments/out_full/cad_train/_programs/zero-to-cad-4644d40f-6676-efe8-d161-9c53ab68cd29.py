import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 80.0
PLATE_THICKNESS = 12.0
POCKET_MARGIN = 10.0
POCKET_DEPTH = 8.0
BOSS_DIAMETER = 30.0
BOSS_HEIGHT = 10.0
BOSS_CLEARANCE = 2.0
BLIND_HOLE_DIAMETER = 6.0
BLIND_HOLE_DEPTH = 8.0
HOLE_PATTERN_RADIUS = 25.0
CHAMFER_SIZE = 0.8
FILLET_RADIUS = 1.2

inner_length = PLATE_LENGTH - 2 * POCKET_MARGIN
inner_width = PLATE_WIDTH - 2 * POCKET_MARGIN
clearance_diameter = BOSS_DIAMETER + 2 * BOSS_CLEARANCE
plate = s3d.box("BasePlate", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS)
pocket = s3d.extrude("PocketTool", s3d.rect(inner_length, inner_width), PLATE_THICKNESS / 2)
s3d.cut(plate, pocket)
island = s3d.cylinder("PocketIsland", clearance_diameter, PLATE_THICKNESS / 2)
s3d.join(plate, island)
boss = s3d.at(s3d.cylinder("Boss", BOSS_DIAMETER, BOSS_HEIGHT), z=PLATE_THICKNESS)
s3d.join(plate, boss)
s3d.chamfer(plate, CHAMFER_SIZE, angle=20)
s3d.soften(plate, FILLET_RADIUS, angle=55)