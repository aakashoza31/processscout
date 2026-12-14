import sand3d as s3d

SHORT_LEG_LEN = 70.0
LONG_LEG_LEN = 100.0
LEG_WIDTH = 15.0
THICKNESS = 10.0
FILLET_RAD = 3.0
HOLE_DIA = 8.0
CHAMFER_DIST = 1.0
SLOT_WIDTH = 5.0
SLOT_LEN = 12.0
SLOT_SPACING = 30.0
MOUNT_HOLE_SPACING = 40.0
REINFORCEMENT_THICK = 3.0
REINFORCEMENT_SIZE = 6.0

base = s3d.extrude("CrossBracket", s3d.poly([
    (-LEG_WIDTH / 2, -LONG_LEG_LEN / 2),
    (LEG_WIDTH / 2, -LONG_LEG_LEN / 2),
    (LEG_WIDTH / 2, -LEG_WIDTH / 2),
    (SHORT_LEG_LEN / 2, -LEG_WIDTH / 2),
    (SHORT_LEG_LEN / 2, LEG_WIDTH / 2),
    (LEG_WIDTH / 2, LEG_WIDTH / 2),
    (LEG_WIDTH / 2, LONG_LEG_LEN / 2),
    (-LEG_WIDTH / 2, LONG_LEG_LEN / 2),
    (-LEG_WIDTH / 2, LEG_WIDTH / 2),
    (-SHORT_LEG_LEN / 2, LEG_WIDTH / 2),
    (-SHORT_LEG_LEN / 2, -LEG_WIDTH / 2),
    (-LEG_WIDTH / 2, -LEG_WIDTH / 2),
], fillet=FILLET_RAD), THICKNESS)
s3d.chamfer(base, CHAMFER_DIST, angle=45)
s3d.hole(base, HOLE_DIA, on=(SHORT_LEG_LEN / 2, 0))
reinforcement = s3d.box("Reinforcement", REINFORCEMENT_THICK, REINFORCEMENT_SIZE, REINFORCEMENT_THICK)
reinforcement = s3d.at(reinforcement, z=THICKNESS)
s3d.join(base, reinforcement)