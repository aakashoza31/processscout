import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 50.0
PLATE_THICKNESS = 5.0
CORNER_RADIUS = 4.0
HEX_BOSS_RADIUS = 6.0
HEX_BOSS_HEIGHT = 8.0
CLEARANCE_HOLE_DIAMETER = 3.0
HOLE_SPACING = 20.0
BOSS_CHAMFER = 0.8

plate = s3d.extrude("ParametricPlate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH, r=CORNER_RADIUS), PLATE_THICKNESS)
boss = s3d.extrude("HexBoss", s3d.polygon(6, 2 * HEX_BOSS_RADIUS), HEX_BOSS_HEIGHT, on=plate.face("top"))
s3d.chamfer(boss, BOSS_CHAMFER, edges="top")
s3d.join(plate, boss)
s3d.hole(plate, CLEARANCE_HOLE_DIAMETER, on=s3d.grid(3, 2, HOLE_SPACING, PLATE_WIDTH / 2))