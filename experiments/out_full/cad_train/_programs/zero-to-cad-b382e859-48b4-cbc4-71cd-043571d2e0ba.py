import sand3d as s3d

BODY_DIAMETER = 80.0
BODY_HEIGHT = 60.0
SHOULDER_DIAMETER = 100.0
SHOULDER_HEIGHT = 10.0
HEX_FLAT_TO_FLAT = 40.0
HEX_DEPTH = 15.0
THROUGH_HOLE_DIA = 20.0
FILLET_RADIUS = 2.0
MOUNT_HOLE_DIA = 6.0
MOUNT_HOLE_SPACING = 70.0
RIB_THICKNESS = 4.0
RIB_HEIGHT = 30.0
RIB_COUNT = 4
KNOB_WIDTH = 30.0
KNOB_HEIGHT = 20.0
KNOB_THICKNESS = 4.0

body = s3d.cylinder("body", BODY_DIAMETER, BODY_HEIGHT)
flange = s3d.at(s3d.cylinder("shoulder", SHOULDER_DIAMETER, SHOULDER_HEIGHT), z=-SHOULDER_HEIGHT)
s3d.join(body, flange)
s3d.pocket(body, s3d.polygon(6, HEX_FLAT_TO_FLAT), depth=HEX_DEPTH, on=body.face("top"))
s3d.hole(body, THROUGH_HOLE_DIA)
s3d.hole(body, MOUNT_HOLE_DIA, on=s3d.grid(2, 1, MOUNT_HOLE_SPACING).turn(ry=90).move(x=0, z=BODY_HEIGHT/2))

def rib(angle):
    tool = s3d.box("rib", RIB_THICKNESS, BODY_DIAMETER, RIB_HEIGHT)
    tool = s3d.at(tool, z=BODY_HEIGHT-RIB_HEIGHT)
    return s3d.transform(tool, rz=angle)

s3d.join(body, [rib(0), rib(90), rib(180), rib(270)])
knob = s3d.extrude("knob", s3d.rect(KNOB_WIDTH, KNOB_HEIGHT, r=FILLET_RADIUS), KNOB_THICKNESS)
knob = s3d.at(knob, x=BODY_DIAMETER/2+KNOB_THICKNESS/2, z=BODY_HEIGHT/2-KNOB_THICKNESS/2)
s3d.join(body, knob)