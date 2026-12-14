import sand3d as s3d

FLANGE_WIDTH = 80.0
FLANGE_HEIGHT = 60.0
FLANGE_THICKNESS = 8.0
RIB_THICKNESS = 4.0
RIB_HEIGHT = 5.0
HOLE_DIA = 8.0
HOLE_OFFSET_X = 20.0
HOLE_OFFSET_Y = 15.0
CHAMFER_DIST = 1.0
REINFORCEMENT_THICKNESS = 2.0
REINFORCEMENT_WIDTH = 10.0
REINFORCEMENT_LENGTH = 30.0
COUNTERSINK_ANGLE = 82.0
OVERLAP = 0.5

plate = s3d.extrude("BasePlate", s3d.rect(FLANGE_WIDTH, FLANGE_HEIGHT, chamfer=CHAMFER_DIST), FLANGE_THICKNESS)
rib_outer = s3d.box("OuterRib", FLANGE_WIDTH + 2 * RIB_THICKNESS, FLANGE_HEIGHT + 2 * RIB_THICKNESS, RIB_HEIGHT)
rib_inner = s3d.box("InnerRibCut", FLANGE_WIDTH, FLANGE_HEIGHT, RIB_HEIGHT)
rib = s3d.cut(rib_outer, rib_inner)
rib = s3d.at(rib, z=FLANGE_THICKNESS - OVERLAP)
s3d.join(plate, rib)

reinforcement = s3d.box("Reinforcement", REINFORCEMENT_WIDTH, REINFORCEMENT_LENGTH, REINFORCEMENT_THICKNESS + OVERLAP)
reinforcement = s3d.at(reinforcement, x=-(FLANGE_WIDTH / 2 - REINFORCEMENT_WIDTH / 2), z=-OVERLAP)
reinforcement_right = s3d.at(s3d.copy(reinforcement), x=FLANGE_WIDTH / 2 - REINFORCEMENT_WIDTH / 2)
s3d.join(plate, reinforcement, reinforcement_right)

hole_points = [(-HOLE_OFFSET_X, -HOLE_OFFSET_Y), (HOLE_OFFSET_X, -HOLE_OFFSET_Y)]
s3d.hole(plate, HOLE_DIA, on=hole_points)
s3d.hole(plate, HOLE_DIA, csk=(FLANGE_THICKNESS + RIB_HEIGHT, COUNTERSINK_ANGLE), on=hole_points)