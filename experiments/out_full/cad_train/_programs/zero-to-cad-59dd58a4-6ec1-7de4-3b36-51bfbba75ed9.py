import sand3d as s3d

LEG_LENGTH = 80.0
LEG_WIDTH = 30.0
HORIZONTAL_LEG_LENGTH = 50.0
THICKNESS = 10.0
SLOT_WIDTH = 12.0
SLOT_LENGTH = 30.0
HOLE_DIAMETER = 5.0
HOLE_VERTICAL_SPACING = 30.0
HOLE_HORIZONTAL_OFFSET = 15.0
CHAMFER_DISTANCE = 1.5
INNER_CHAMFER = 0.8
RIB_THICKNESS = 6.0
RIB_HEIGHT = 4.0
RIB_LENGTH = 20.0
CLEARANCE_POCKET_DEPTH = 6.0
CLEARANCE_POCKET_WIDTH = 20.0
CLEARANCE_POCKET_LENGTH = 30.0

base = s3d.extrude("L-shaped base", s3d.poly([(-25, -39.2), (-24.2, -40), (23.5, -40), (25, -38.5), (25, -11.5), (23.5, -10), (5, -10), (5, 38.5), (3.5, 40), (-23.5, 40), (-25, 38.5)]), THICKNESS)
s3d.pocket(base, s3d.rect(SLOT_WIDTH, SLOT_LENGTH), depth=THICKNESS, on=s3d.Frame((-1, 0, THICKNESS)))
s3d.hole(base, HOLE_DIAMETER, on=[s3d.Frame((-10, -15, THICKNESS)), s3d.Frame((-10, 15, THICKNESS)), s3d.Frame((-15, -25, THICKNESS)), s3d.Frame((15, -25, THICKNESS))])
rib = s3d.at(s3d.extrude("Reinforcement rib", s3d.poly([(-25, -40), (-19, -40), (-19, -20)]), RIB_HEIGHT), z=THICKNESS-RIB_HEIGHT)
s3d.join(base, rib)
s3d.pocket(base, s3d.rect(CLEARANCE_POCKET_WIDTH, CLEARANCE_POCKET_LENGTH), depth=CLEARANCE_POCKET_DEPTH, on=s3d.Frame((0, -25, THICKNESS)))