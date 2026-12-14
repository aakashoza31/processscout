import sand3d as s3d

PLATE_THICKNESS = 5.0
CROSS_ARM_LENGTH = 40.0
CROSS_ARM_WIDTH = 20.0
CENTRAL_OCTAGON_DIA = 30.0
HOLE_DIAMETER = 5.0
HOLE_SPACING = 15.0
FILLET_RADIUS = 2.0
BOSS_RADIUS = 8.0
BOSS_HEIGHT = 4.0

TOTAL_WIDTH = 2 * CROSS_ARM_LENGTH + CROSS_ARM_WIDTH
NUM_HOLES = int(TOTAL_WIDTH / HOLE_SPACING) + 1

vertical = s3d.extrude("vertical arm", s3d.rect(CROSS_ARM_WIDTH, TOTAL_WIDTH), PLATE_THICKNESS)
horizontal = s3d.extrude("horizontal arm", s3d.rect(TOTAL_WIDTH, CROSS_ARM_WIDTH), PLATE_THICKNESS)
plate = s3d.join(vertical, horizontal)
octagon = s3d.extrude("octagon cutter", s3d.polygon(8, CENTRAL_OCTAGON_DIA), PLATE_THICKNESS, on=s3d.Frame().turn(rz=22.5))
s3d.cut(plate, octagon)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(NUM_HOLES, NUM_HOLES, HOLE_SPACING, HOLE_SPACING))
boss = s3d.at(s3d.cylinder("boss", 2 * BOSS_RADIUS, BOSS_HEIGHT), z=PLATE_THICKNESS)
s3d.join(plate, boss)
s3d.chamfer(plate, FILLET_RADIUS, edges="side", angle=30)
