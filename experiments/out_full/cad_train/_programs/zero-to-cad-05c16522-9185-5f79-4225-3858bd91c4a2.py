import sand3d as s3d

CENTRAL_WIDTH = 20.0
ARM_LENGTH = 30.0
ARM_WIDTH = 20.0
THICKNESS = 10.0
HOLE_DIAMETER = 5.0
HOLE_SPACING = 10.0
POCKET_WIDTH = 30.0
POCKET_LENGTH = 30.0
POCKET_DEPTH = 5.0
FILLET_RADIUS = 0.7
CHAMFER_DISTANCE = 0.5
BOSS_RADIUS = 3.0
BOSS_HEIGHT = 2.0

plate = s3d.extrude("Cross plate", s3d.rect(ARM_LENGTH * 2 + CENTRAL_WIDTH, ARM_WIDTH), THICKNESS)
vertical_arm = s3d.extrude("Vertical arm", s3d.rect(ARM_WIDTH, ARM_LENGTH * 2 + CENTRAL_WIDTH), THICKNESS)
s3d.join(plate, vertical_arm)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(3, 3, HOLE_SPACING, HOLE_SPACING))
s3d.pocket(plate, s3d.rect(POCKET_WIDTH, POCKET_LENGTH), depth=POCKET_DEPTH)
s3d.fillet(plate, FILLET_RADIUS, edges="side")
s3d.chamfer(plate, CHAMFER_DISTANCE, edges="top")

def boss(x, y):
    return s3d.at(s3d.cylinder("boss", BOSS_RADIUS * 2, BOSS_HEIGHT), x=x, y=y)

s3d.join(plate, boss(ARM_LENGTH + CENTRAL_WIDTH / 2, 0), boss(-(ARM_LENGTH + CENTRAL_WIDTH / 2), 0), boss(0, ARM_LENGTH + CENTRAL_WIDTH / 2), boss(0, -(ARM_LENGTH + CENTRAL_WIDTH / 2)))