import sand3d as s3d
OUTER_DIAMETER = 80
LENGTH = 30
WALL_THICKNESS = 2
VENT_DIAMETER = 20
VENT_PATTERN_RADIUS = 15
VENT_HOLE_DIAMETER = 2
VENT_COUNT = 8
CHAMFER_DIST = 0.5
TAB_WIDTH = 10
TAB_HEIGHT = 5
TAB_COUNT = 6
RIB_THICKNESS = 2
RIB_HEIGHT = 8

outer = s3d.cylinder("drum", OUTER_DIAMETER, LENGTH)
tabs = s3d.at(s3d.box("tab", TAB_WIDTH, TAB_HEIGHT, LENGTH), on=s3d.ring(TAB_COUNT, OUTER_DIAMETER / 2 + TAB_HEIGHT / 2))
s3d.join(outer, tabs)
cavity = s3d.at(s3d.cylinder("cavity", OUTER_DIAMETER - 2 * WALL_THICKNESS, LENGTH - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(outer, cavity)
s3d.hole(outer, VENT_DIAMETER, on=outer.face("top"))
s3d.hole(outer, VENT_HOLE_DIAMETER, on=s3d.ring(VENT_COUNT, VENT_PATTERN_RADIUS).move(z=LENGTH))
ribs = s3d.at(s3d.box("rib", RIB_THICKNESS, LENGTH, RIB_HEIGHT), y=OUTER_DIAMETER / 2 - RIB_THICKNESS / 2, on=s3d.ring(6, 0))
s3d.join(outer, ribs)
s3d.chamfer(outer, CHAMFER_DIST, edges="top")