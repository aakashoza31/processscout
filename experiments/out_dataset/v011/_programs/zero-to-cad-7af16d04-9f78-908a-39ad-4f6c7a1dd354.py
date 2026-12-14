import sand3d as s3d
OUTER_DIAMETER = 50
KNOB_LENGTH = 30
FLANGE_WIDTH = 80
FLANGE_HEIGHT = 12
FLANGE_THICKNESS = 4
SLOT_WIDTH = 6
SLOT_DEPTH = 20
THREAD_DIAMETER = 6
FILLET_RADIUS = 0.5
CHAMFER_SIZE = 1
RIB_THICKNESS = 2
RIB_HEIGHT = 8
RIB_COUNT = 3
body = s3d.at(s3d.cylinder("Knob", OUTER_DIAMETER, KNOB_LENGTH), z=FLANGE_THICKNESS)
s3d.chamfer(body, CHAMFER_SIZE, edges="top bottom", angle=30)
flange = s3d.at(s3d.box("Flange", FLANGE_WIDTH, FLANGE_HEIGHT, FLANGE_THICKNESS), z=0)
slot = s3d.at(s3d.box("Slot", FLANGE_THICKNESS * 2, SLOT_WIDTH, SLOT_DEPTH), x=FLANGE_WIDTH / 2 - FLANGE_THICKNESS / 2, z=FLANGE_THICKNESS / 2)
s3d.cut(flange, slot)
s3d.fillet(flange, FILLET_RADIUS, edges="side")
s3d.join(body, flange)
ribs = s3d.at(s3d.box("Rib", RIB_THICKNESS, RIB_HEIGHT, KNOB_LENGTH), on=s3d.ring(RIB_COUNT, OUTER_DIAMETER / 2 - RIB_THICKNESS / 2), z=FLANGE_THICKNESS)
s3d.join(body, ribs)
s3d.hole(body, THREAD_DIAMETER)
s3d.at(body, z=0)