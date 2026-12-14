import sand3d as s3d
KNOB_DIAMETER = 70.0
KNOB_HEIGHT = 25.0
WALL_THICKNESS = 0.8
CENTRAL_HOLE_DIAMETER = 12.0
RIB_COUNT = 12
RIB_WIDTH = 4.0
RIB_HEIGHT = 6.0
RIB_THICKNESS = 3.0
FILLET_RADIUS = 2.0
CHAMFER_DISTANCE = 0.5
TAB_WIDTH = 15.0
TAB_HEIGHT = 10.0
TAB_THICKNESS = WALL_THICKNESS
body = s3d.at(s3d.extrude("Knob", s3d.circle(KNOB_DIAMETER), KNOB_HEIGHT), x=-0.4)
cavity = s3d.at(s3d.extrude("Cavity", s3d.circle(KNOB_DIAMETER - 2 * WALL_THICKNESS), KNOB_HEIGHT - WALL_THICKNESS), x=-0.4)
s3d.cut(body, cavity)
tab = s3d.at(s3d.box("Tab", TAB_THICKNESS, TAB_WIDTH, TAB_HEIGHT), x=35.0, z=KNOB_HEIGHT - TAB_HEIGHT)
s3d.join(body, tab)
s3d.hole(body, CENTRAL_HOLE_DIAMETER)
s3d.chamfer(body, CHAMFER_DISTANCE, edges="bottom", angle=20)