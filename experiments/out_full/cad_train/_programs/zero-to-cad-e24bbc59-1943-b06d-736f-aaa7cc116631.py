import sand3d as s3d

BASE_LENGTH = 70.0
BASE_WIDTH = 20.0
BASE_THICKNESS = 4.0
RIB_WIDTH = 2.0
RIB_HEIGHT = 3.0
RIB_SPACING = 5.0
KNOB_DIAMETER = 30.0
KNOB_HEIGHT = 10.0
FILLET_RADIUS = 1.5
CHAMFER_DISTANCE = 0.8

base = s3d.extrude("Base", s3d.rect(BASE_LENGTH, BASE_WIDTH, r=FILLET_RADIUS), BASE_THICKNESS)
s3d.chamfer(base, CHAMFER_DISTANCE, edges="bottom")
rib_count = int((BASE_LENGTH - RIB_SPACING) / (RIB_SPACING + RIB_WIDTH))
ribs = s3d.at(s3d.box("Rib", RIB_WIDTH, RIB_HEIGHT, 0.4), on=s3d.grid(rib_count, 1, RIB_SPACING + RIB_WIDTH), z=BASE_THICKNESS)
s3d.join(base, ribs)
knob = s3d.at(s3d.cylinder("Knob", KNOB_DIAMETER, KNOB_HEIGHT), z=BASE_THICKNESS + 0.4)
s3d.join(base, knob)