import sand3d as s3d

OUTER_DIAMETER = 80.0
THICKNESS = 5.0
INNER_RADIUS = OUTER_DIAMETER / 2 - THICKNESS
CUT_DEPTH = THICKNESS - 0.8
DOME_HEIGHT = 15.0
DOME_TOP_RADIUS = INNER_RADIUS * 0.6
HOLE_DIAMETER = 5.0
HOLE_COUNT = 12
HOLE_RADIUS_POS = INNER_RADIUS * 0.7
CHAMFER_DISTANCE = 0.5
RIB_WIDTH = 2.0
RIB_HEIGHT = 3.0
RIB_COUNT = 8
TAB_WIDTH = 6.0
TAB_LENGTH = 12.0
TAB_THICKNESS = THICKNESS
JOIN_OVERLAP = 0.01

plate = s3d.cylinder("Part", OUTER_DIAMETER, THICKNESS)
s3d.pocket(plate, s3d.circle(INNER_RADIUS * 2), depth=CUT_DEPTH, on=plate.face("top"))
dome = s3d.at(s3d.cone("Inner dome", DOME_TOP_RADIUS * 2, DOME_HEIGHT + JOIN_OVERLAP, d2=INNER_RADIUS * 2), z=-(DOME_HEIGHT + JOIN_OVERLAP))
s3d.join(plate, dome)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.ring(HOLE_COUNT, HOLE_RADIUS_POS))
s3d.chamfer(plate, CHAMFER_DISTANCE, edges="top", angle=30)
ribs = s3d.at(s3d.box("Underside rib", RIB_WIDTH, RIB_HEIGHT, THICKNESS / 2), on=s3d.ring(RIB_COUNT, INNER_RADIUS / 2), z=-THICKNESS / 2)
s3d.join(plate, ribs)
tabs = s3d.at(s3d.box("Mounting tab", TAB_WIDTH, TAB_LENGTH, TAB_THICKNESS), on=s3d.ring(4, OUTER_DIAMETER / 2 - TAB_WIDTH / 2), z=0)
s3d.join(plate, tabs)