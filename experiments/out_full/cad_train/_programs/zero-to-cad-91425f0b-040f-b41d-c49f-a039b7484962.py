import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 8.0
BOSS_DIAMETER = 30.0
BOSS_HEIGHT = 12.0
HOLE_SPACING = 40.0
HOLE_DIAMETER = 10.0
CBORE_DIAMETER = 7.0
CBORE_DEPTH = 4.0
CORNER_FILLET = 5.0
TOP_CHAMFER = 1.0
PROTRUSION_RADIUS = 10.0
PROTRUSION_OFFSET = 30.0

plate = s3d.extrude("plate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH, r=CORNER_FILLET), PLATE_THICKNESS)
s3d.chamfer(plate, TOP_CHAMFER, edges="bottom", angle=30.0)
protrusion = s3d.at(s3d.cylinder("protrusion", 2 * PROTRUSION_RADIUS, PLATE_THICKNESS), x=PROTRUSION_OFFSET)
s3d.join(plate, protrusion)
boss = s3d.cylinder("boss", BOSS_DIAMETER, BOSS_HEIGHT)
s3d.join(plate, boss)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(2, 1, HOLE_SPACING))