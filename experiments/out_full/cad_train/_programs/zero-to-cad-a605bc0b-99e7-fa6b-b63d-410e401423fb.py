import sand3d as s3d

OUTER_RADIUS = 30.0
INNER_RADIUS = 15.0
HOUSING_LENGTH = 40.0
TAB_HEIGHT = 12.0
TAB_WIDTH = 10.0
TAB_THICKNESS = 4.0
TAB_OVERLAP = 0.5
TAB_COUNT = 4
BOLT_HOLE_DIAMETER = 5.0
INTERIOR_FILLET_RADIUS = 2.0
CHAMFER_DISTANCE = 1.0

housing = s3d.tube("housing", OUTER_RADIUS * 2, INNER_RADIUS * 2, HOUSING_LENGTH)
tab_frames = s3d.ring(TAB_COUNT, OUTER_RADIUS + TAB_THICKNESS / 2 - TAB_OVERLAP)
tabs = s3d.at(s3d.box("tab", TAB_THICKNESS, TAB_WIDTH, TAB_HEIGHT), on=tab_frames, z=HOUSING_LENGTH / 2)
s3d.join(housing, tabs)
s3d.hole(housing, BOLT_HOLE_DIAMETER, on=tab_frames.move(z=HOUSING_LENGTH / 2))
s3d.chamfer(housing, INTERIOR_FILLET_RADIUS / 2, edges="all", angle=30)