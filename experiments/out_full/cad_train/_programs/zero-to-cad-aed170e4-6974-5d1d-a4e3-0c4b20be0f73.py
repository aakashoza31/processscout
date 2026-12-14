import sand3d as s3d

KNOB_DIAMETER = 60.0
KNOB_LENGTH = 30.0
WALL_THICKNESS = 4.0
RIB_HEIGHT = 3.0
RIB_WIDTH = 4.0
RIB_COUNT = 12
SET_SCREW_DIAMETER = 3.0
COUNTERBORE_DIAMETER = 6.0
COUNTERBORE_DEPTH = 5.0
CHAMFER_SIZE = 1.0

knob = s3d.cylinder("Knob", KNOB_DIAMETER, KNOB_LENGTH)
s3d.chamfer(knob, CHAMFER_SIZE, edges="top")
rib_center_radius = KNOB_DIAMETER / 2 - WALL_THICKNESS - RIB_WIDTH / 2
rib = s3d.at(s3d.extrude("Rib", s3d.rect(RIB_WIDTH, RIB_HEIGHT), KNOB_LENGTH), x=rib_center_radius, z=KNOB_LENGTH)
s3d.join(knob, rib)
hole_center_radius = KNOB_DIAMETER / 2 - WALL_THICKNESS / 2
s3d.hole(knob, SET_SCREW_DIAMETER, on=knob.face("top").move(x=hole_center_radius), cbore=(COUNTERBORE_DIAMETER, COUNTERBORE_DEPTH))