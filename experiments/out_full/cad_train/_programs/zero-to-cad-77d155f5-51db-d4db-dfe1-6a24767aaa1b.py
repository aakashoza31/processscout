import sand3d as s3d

CONDUIT_LENGTH = 80.0
CONDUIT_WIDTH = 30.0
CONDUIT_HEIGHT = 20.0
WALL_THICKNESS = 1.0
CHAMFER_SIZE = 0.5
HOLE_DIAMETER = 3.0
HOLE_SPACING = 15.0
NUM_HOLES = 3
EDGE_CLEARANCE = 5.0
RIB_THICKNESS = 0.8
RIB_HEIGHT = 4.0

outer = s3d.extrude("conduit", s3d.rect(CONDUIT_WIDTH, CONDUIT_HEIGHT), CONDUIT_LENGTH)
s3d.chamfer(outer, CHAMFER_SIZE, edges="bottom")
inner = s3d.box("inner cutter", CONDUIT_WIDTH - 2 * WALL_THICKNESS, CONDUIT_HEIGHT - 2 * WALL_THICKNESS, CONDUIT_LENGTH + 2 * WALL_THICKNESS)
inner = s3d.at(inner, z=-WALL_THICKNESS)
s3d.cut(outer, inner)
rib = s3d.box("internal rib", RIB_THICKNESS, RIB_HEIGHT, CONDUIT_LENGTH)
rib = s3d.at(rib, x=-CONDUIT_WIDTH / 2 + WALL_THICKNESS + RIB_THICKNESS / 2, y=-CONDUIT_HEIGHT / 2 + WALL_THICKNESS + RIB_HEIGHT / 2)
s3d.join(outer, rib)
frames = s3d.grid(NUM_HOLES, 1, HOLE_SPACING, on=s3d.Frame((0, 0, CONDUIT_LENGTH / 2 + EDGE_CLEARANCE), normal=(1, 0, 0)))
s3d.hole(outer, HOLE_DIAMETER, on=frames)
s3d.hole(outer, HOLE_DIAMETER, on=s3d.grid(NUM_HOLES, 1, HOLE_SPACING, on=s3d.Frame((0, 0, CONDUIT_LENGTH / 2 + EDGE_CLEARANCE), normal=(-1, 0, 0))))