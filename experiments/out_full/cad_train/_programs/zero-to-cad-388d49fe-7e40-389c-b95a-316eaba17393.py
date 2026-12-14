import sand3d as s3d

OUTER_DIAMETER = 80.0
FLANGE_THICKNESS = 8.0
CENTRAL_HOLE_DIAMETER = 20.0
RIB_WIDTH = 6.0
RIB_HEIGHT = 2.5
MOUNT_HOLE_DIAMETER = 8.0
MOUNT_HOLE_RADIUS = 30.0
TAB_WIDTH = 20.0
TAB_HEIGHT = 15.0
TAB_THICKNESS = FLANGE_THICKNESS
TAB_HOLE_DIAMETER = 5.0
TOP_FILLET = 1.0
REINFORCEMENT_THICKNESS = 2.0
REINFORCEMENT_WIDTH = 40.0
REINFORCEMENT_HEIGHT = 6.0
OVERLAP = 0.5

flange = s3d.cylinder("flange", OUTER_DIAMETER, FLANGE_THICKNESS)
s3d.hole(flange, CENTRAL_HOLE_DIAMETER)
rib_outer = s3d.at(s3d.cylinder("rib_outer", CENTRAL_HOLE_DIAMETER + 2 * RIB_WIDTH, RIB_HEIGHT), z=FLANGE_THICKNESS - OVERLAP)
rib_inner = s3d.at(s3d.cylinder("rib_inner", CENTRAL_HOLE_DIAMETER, RIB_HEIGHT + OVERLAP), z=FLANGE_THICKNESS - OVERLAP)
s3d.cut(rib_outer, rib_inner)
s3d.join(flange, rib_outer)
s3d.hole(flange, MOUNT_HOLE_DIAMETER, on=s3d.ring(4, MOUNT_HOLE_RADIUS))
tab_x = OUTER_DIAMETER / 2 - OVERLAP - TAB_WIDTH / 2
tab = s3d.at(s3d.box("tab", TAB_WIDTH, TAB_HEIGHT, TAB_THICKNESS), x=tab_x)
s3d.join(flange, tab)
s3d.hole(flange, TAB_HOLE_DIAMETER, on=[s3d.Frame((tab_x, 0, 0))])
reinforcement_y = -OUTER_DIAMETER / 4 - REINFORCEMENT_HEIGHT / 2
reinforcement = s3d.at(s3d.box("reinforcement", REINFORCEMENT_WIDTH, REINFORCEMENT_HEIGHT, REINFORCEMENT_THICKNESS), x=-REINFORCEMENT_WIDTH / 2, y=reinforcement_y, z=-REINFORCEMENT_THICKNESS + OVERLAP)
s3d.join(flange, reinforcement)
s3d.chamfer(flange, TOP_FILLET, angle=30)