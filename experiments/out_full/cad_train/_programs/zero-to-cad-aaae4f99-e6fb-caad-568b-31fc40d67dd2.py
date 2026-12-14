import sand3d as s3d

SHANK_DIAMETER = 12.0
SHANK_LENGTH = 30.0
HEAD_DIAMETER = 30.0
HEAD_HEIGHT = 10.0
CHAMFER_DISTANCE = 1.0
SET_SCREW_DIAMETER = 3.0
SET_SCREW_CBORE_DIAMETER = 6.0
SET_SCREW_OFFSET_RATIO = 0.5

shank_radius = SHANK_DIAMETER / 2
head_radius = HEAD_DIAMETER / 2
arc_radius = ((head_radius - shank_radius) ** 2 + HEAD_HEIGHT ** 2) ** 0.5 / 2
arc_cx = (head_radius + shank_radius) / 2
arc_cz = SHANK_LENGTH + HEAD_HEIGHT / 2
bevel_angle = CHAMFER_DISTANCE / arc_radius * 180 / 3.14
profile = s3d.poly([(0, 0), (shank_radius, 0), (shank_radius, SHANK_LENGTH), s3d.arc(center=(arc_cx, arc_cz), r=arc_radius, start=225, end=405 - bevel_angle), (head_radius - CHAMFER_DISTANCE, SHANK_LENGTH + HEAD_HEIGHT), (0, SHANK_LENGTH + HEAD_HEIGHT)])
part = s3d.revolve("Part", profile)
s3d.hole(part, SET_SCREW_DIAMETER, cbore=(SET_SCREW_CBORE_DIAMETER, HEAD_HEIGHT * 0.6), on=(head_radius * SET_SCREW_OFFSET_RATIO, 0))
notch = s3d.box("notch", SHANK_LENGTH * 0.2, SHANK_DIAMETER * 0.3, SHANK_DIAMETER * 0.4)
notch = s3d.at(notch, x=SHANK_DIAMETER / 2 + SHANK_DIAMETER * 0.15, z=SHANK_LENGTH / 2 - SHANK_DIAMETER * 0.1)
s3d.cut(part, notch)