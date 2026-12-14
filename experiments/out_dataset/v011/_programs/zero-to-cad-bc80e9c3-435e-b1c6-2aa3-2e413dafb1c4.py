import sand3d as s3d

OUTER_DIAMETER = 60.0
INNER_DIAMETER = 22.0
COLLAR_THICKNESS = 10.0
GROOVE_DEPTH = 2.0
GROOVE_WIDTH = 3.0
SET_SCREW_DIAMETER = 5.0
SET_SCREW_HEAD_DIAMETER = 8.0
SET_SCREW_HEAD_HEIGHT = 2.0
SET_SCREW_ANGLE = 45.0
CHAMFER_DISTANCE = 0.5

collar = s3d.tube("Collar", OUTER_DIAMETER, INNER_DIAMETER, COLLAR_THICKNESS)
s3d.pocket(collar, s3d.circle(OUTER_DIAMETER - 2 * GROOVE_DEPTH), depth=4, on=collar.face("bottom"))
radial = s3d.Frame((0, 0, 0), normal=(1, 1, 0), up=(0, 0, 1)).turn(rz=SET_SCREW_ANGLE - 45)
pocket = s3d.at(s3d.cylinder("Set-screw pocket", SET_SCREW_DIAMETER, OUTER_DIAMETER / 2 - INNER_DIAMETER / 2 - 2 + 2), on=radial, z=29)
s3d.cut(collar, pocket)
head = s3d.at(s3d.cylinder("Set-screw head", SET_SCREW_HEAD_DIAMETER, SET_SCREW_HEAD_HEIGHT), on=radial, z=29)
s3d.join(collar, head)
s3d.chamfer(collar, CHAMFER_DISTANCE, edges="top")