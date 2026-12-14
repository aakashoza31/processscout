import sand3d as s3d
CLAMP_LENGTH = 80
CLAMP_HEIGHT = 30
CLAMP_THICKNESS = 10
SHOULDER_WIDTH = 25
SHOULDER_HEIGHT = 12
SCREW_DIAMETER = 4
CHAMFER_DIST = 1
RIB_HEIGHT = 6
RIB_WIDTH = 3
SLOT_WIDTH = 5
SLOT_DEPTH = 6
body = s3d.extrude("Clamp", s3d.poly([(-17.5, -21), (-7.5, -21), (-12.5, 9), (12.5, 9), (12.5, 21), (-12.5, 21)]), CLAMP_LENGTH)
rib = s3d.at(s3d.box("Rib", RIB_WIDTH, RIB_HEIGHT, CLAMP_LENGTH), x=-15, y=-6)
s3d.join(body, rib)
slot = s3d.at(s3d.box("Slot", CLAMP_THICKNESS * 2, SLOT_DEPTH, SLOT_WIDTH), x=-6.5, y=-6, z=CLAMP_LENGTH / 4)
s3d.cut(body, slot)
s3d.hole(body, SCREW_DIAMETER, on=(0, 15))