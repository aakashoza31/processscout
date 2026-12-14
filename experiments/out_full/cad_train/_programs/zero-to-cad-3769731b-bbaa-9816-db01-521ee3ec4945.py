import sand3d as s3d
LENGTH = 70.0
WIDTH = 40.0
THICKNESS = 6.0
CORNER_RADIUS = 4.0
RIB_HEIGHT = 4.0
RIB_WIDTH = 8.0
HOLE_DIA = 5.0
HOLE_SPACING = 12.0
NUM_HOLES = 5
SLOT_WIDTH = 6.0
SLOT_HEIGHT = 3.0
CHAMFER_SIZE = 0.5
SIDE_RIB_HEIGHT = RIB_HEIGHT / 2
SIDE_RIB_LENGTH = 8.0
SIDE_RIB_WIDTH = RIB_WIDTH / 2
base = s3d.extrude("Base", s3d.rect(LENGTH, WIDTH, r=CORNER_RADIUS), THICKNESS)
s3d.pocket(base, s3d.slot(SLOT_WIDTH, SLOT_HEIGHT), depth=THICKNESS)
rib = s3d.at(s3d.box("CentralRib", LENGTH - 10, RIB_WIDTH, RIB_HEIGHT), z=THICKNESS)
s3d.join(base, rib)
side_ribs = s3d.at(s3d.box("SideRib", SIDE_RIB_LENGTH, SIDE_RIB_WIDTH, SIDE_RIB_HEIGHT), on=[s3d.Frame((-LENGTH / 2 + SIDE_RIB_LENGTH / 2 + 2, 0, THICKNESS)), s3d.Frame((LENGTH / 2 - SIDE_RIB_LENGTH / 2 - 2, 0, THICKNESS))])
s3d.join(base, side_ribs)
s3d.hole(base, HOLE_DIA, on=s3d.grid(NUM_HOLES, 1, HOLE_SPACING))
s3d.chamfer(base, CHAMFER_SIZE, edges="side", angle=89)