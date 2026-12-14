import sand3d as s3d

BRACKET_LENGTH = 80.0
BRACKET_WIDTH = 30.0
BRACKET_THICKNESS = 8.0
SLOT_MARGIN = 5.0
SLOT_WIDTH = 6.0
RIB_WIDTH = 8.0
RIB_HEIGHT = 6.0
RIB_OFFSET = 5.0
SET_SCREW_DIAMETER = 4.0
SET_SCREW_HEAD_DIAMETER = 7.0
SET_SCREW_HEAD_ANGLE = 90.0
SET_SCREW_OFFSET = 20.0
MOUNT_HOLE_DIAMETER = 5.0
MOUNT_HOLE_OFFSET = 10.0
CHAMFER_DIST = 0.8

base = s3d.extrude("bracket", s3d.poly([(-39.2, -15), (39.2, -15), (40, -14.2), (40, 14.2), (39.2, 15), (-39.2, 15), (-40, 14.2), (-40, -14.2)]), BRACKET_THICKNESS)
s3d.hole(base, MOUNT_HOLE_DIAMETER, on=[(-30, 0), (30, 0)])
s3d.pocket(base, s3d.slot(BRACKET_LENGTH - 2 * SLOT_MARGIN, SLOT_WIDTH), depth=BRACKET_THICKNESS, on=base.face("top").move(y=7))
rib = s3d.at(s3d.extrude("rib", s3d.poly([(-39.2, 2), (39.2, 2), (40, 2.8), (40, 9.2), (39.2, 10), (-39.2, 10), (-40, 9.2), (-40, 2.8)]), RIB_HEIGHT), z=BRACKET_THICKNESS)
s3d.join(base, rib)
s3d.hole(base, SET_SCREW_DIAMETER, on=(-20, 6), depth=RIB_HEIGHT, csk=(SET_SCREW_HEAD_DIAMETER, SET_SCREW_HEAD_ANGLE))