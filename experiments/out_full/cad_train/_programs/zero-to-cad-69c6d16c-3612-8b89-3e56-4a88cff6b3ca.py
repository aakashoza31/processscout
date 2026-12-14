import sand3d as s3d

KNOB_WIDTH = 80.0
KNOB_HEIGHT = 20.0
BASE_THICKNESS = 4.0
RIB_WIDTH = 5.0
RIB_HEIGHT = 12.0
RIB_SPACING = 10.0
RIB_DEPTH = 2.0
CAVITY_RADIUS = 8.0
TOP_FILLET = 1.0
EDGE_CHAMFER = 0.8

knob = s3d.at(s3d.box("Knob", KNOB_WIDTH, BASE_THICKNESS, KNOB_HEIGHT), y=-3 * BASE_THICKNESS / 4)
s3d.fillet(knob, TOP_FILLET, edges="top")
s3d.chamfer(knob, EDGE_CHAMFER, edges="bottom")
ribs = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_DEPTH, RIB_HEIGHT), on=s3d.grid(8, 1, RIB_SPACING), y=0)
s3d.join(knob, ribs)
s3d.hole(knob, CAVITY_RADIUS * 2, depth=BASE_THICKNESS + RIB_DEPTH, on=knob.face("top"))