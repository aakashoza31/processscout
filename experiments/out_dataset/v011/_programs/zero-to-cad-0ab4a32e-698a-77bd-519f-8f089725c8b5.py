import sand3d as s3d

LEG_HEIGHT = 70.0
LEG_WIDTH = 30.0
THICKNESS = 8.0
FOOT_LENGTH = 60.0
FOOT_WIDTH = 30.0
SLOT_WIDTH = 12.0
SLOT_HEIGHT = 40.0
SLOT_OFFSET = 5.0
HOLE_DIAMETER = 5.0
HOLE_SPACING = 20.0
FILLET_RADIUS = 2.0

part = s3d.extrude("LBracketSupport", s3d.poly([
    (-28.0, -54.0), (30.0, -54.0), (30.0, -24.0), (22.0, -24.0),
    (22.0, -16.0), (0.0, -16.0), (0.0, 54.0), (-30.0, 54.0),
    (-30.0, -52.0), s3d.arc(center=(-28.0, -52.0), r=2.0, start=180, end=270)
]), THICKNESS)
slot = s3d.at(s3d.extrude("slot cutter", s3d.rect(SLOT_WIDTH, SLOT_HEIGHT), 16.0), x=-19.0, y=4.0, z=-4.0)
s3d.cut(part, slot)
s3d.hole(part, HOLE_DIAMETER, on=[(-12.0, -6.0), (-12.0, 44.0), (-4.0, -6.0), (-4.0, 44.0), (0.0, -39.0), (26.0, -39.0)])