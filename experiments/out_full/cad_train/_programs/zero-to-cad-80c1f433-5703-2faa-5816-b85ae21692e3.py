import sand3d as s3d

SHAFT_DIA = 20.0
SHOULDER_DIA = 40.0
SHAFT_LEN = 60.0
SHOULDER_LEN = 20.0
FILLET_RAD = 1.5
SET_SCREW_DIA = 5.0
KEYWAY_WIDTH = 4.0
KEYWAY_DEPTH = 6.0

shaft = s3d.extrude("shaft", s3d.circle(SHAFT_DIA), SHAFT_LEN)
shoulder = s3d.cone("tapered_shoulder", SHAFT_DIA, SHOULDER_LEN, d2=SHOULDER_DIA)
shoulder = s3d.at(shoulder, z=SHAFT_LEN)
part = s3d.join(shaft, shoulder)
s3d.fillet(part, FILLET_RAD, edges="all")
keyway = s3d.box("keyway_tool", KEYWAY_DEPTH, KEYWAY_WIDTH, SHAFT_LEN)
keyway = s3d.at(keyway, x=SHAFT_DIA/2-KEYWAY_DEPTH/2, z=-SHAFT_LEN/2)
s3d.cut(part, keyway)