import sand3d as s3d

PLATE_THICKNESS = 8
ARM_LENGTH = 70
ARM_WIDTH = 25
CENTRAL_CAVITY_DIAMETER = 30
CENTRAL_CAVITY_DEPTH = 5
CHAMFER_SIZE = 2
HOLE_DIAMETER = 5
HOLE_SPACING = 20
HOLE_ROWS = 3
HOLE_COLS = 3
BOSS_OUTER_DIAMETER = 45
BOSS_INNER_DIAMETER = 40
BOSS_HEIGHT = 2
TAB_LENGTH = 12
TAB_WIDTH = 8
TAB_HOLE_DIAMETER = 3
TAB_COUNTERBORE_DIAMETER = 6
COUNTERBORE_DEPTH = 2
OVERLAP = 2
OFFSET_Z = -1

plate = s3d.at(s3d.extrude("Cross plate", s3d.poly([
    (-ARM_WIDTH / 2, -ARM_LENGTH / 2), (ARM_WIDTH / 2, -ARM_LENGTH / 2),
    (ARM_WIDTH / 2, -ARM_WIDTH / 2 - CHAMFER_SIZE), (ARM_WIDTH / 2 + CHAMFER_SIZE, -ARM_WIDTH / 2),
    (ARM_LENGTH / 2, -ARM_WIDTH / 2), (ARM_LENGTH / 2, ARM_WIDTH / 2),
    (ARM_WIDTH / 2 + CHAMFER_SIZE, ARM_WIDTH / 2), (ARM_WIDTH / 2, ARM_WIDTH / 2 + CHAMFER_SIZE),
    (ARM_WIDTH / 2, ARM_LENGTH / 2), (-ARM_WIDTH / 2, ARM_LENGTH / 2),
    (-ARM_WIDTH / 2, ARM_WIDTH / 2 + CHAMFER_SIZE), (-ARM_WIDTH / 2 - CHAMFER_SIZE, ARM_WIDTH / 2),
    (-ARM_LENGTH / 2, ARM_WIDTH / 2), (-ARM_LENGTH / 2, -ARM_WIDTH / 2),
    (-ARM_WIDTH / 2 - CHAMFER_SIZE, -ARM_WIDTH / 2), (-ARM_WIDTH / 2, -ARM_WIDTH / 2 - CHAMFER_SIZE)
]), PLATE_THICKNESS), z=1)
boss = s3d.at(s3d.tube("Bottom annular boss", BOSS_OUTER_DIAMETER, BOSS_INNER_DIAMETER, BOSS_HEIGHT), z=1)
s3d.join(plate, boss)
s3d.pocket(plate, s3d.circle(CENTRAL_CAVITY_DIAMETER), depth=CENTRAL_CAVITY_DEPTH, on=plate.face("top"))
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(HOLE_COLS, HOLE_ROWS, HOLE_SPACING, HOLE_SPACING).move(z=1))

def tab(x, y, turned=False):
    ob = s3d.box("Tab", TAB_LENGTH if turned else TAB_WIDTH, TAB_WIDTH if turned else TAB_LENGTH, PLATE_THICKNESS)
    s3d.hole(ob, TAB_HOLE_DIAMETER, cbore=(TAB_COUNTERBORE_DIAMETER, COUNTERBORE_DEPTH))
    return s3d.at(ob, x=x, y=y, z=0)

right = ARM_LENGTH / 2 + TAB_LENGTH / 2 - OVERLAP
left = -right
s3d.join(plate, tab(right, 0), tab(left, 0), tab(0, right, True), tab(0, left, True))