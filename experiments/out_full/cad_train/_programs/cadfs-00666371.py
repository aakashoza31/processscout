import sand3d as s3d
import math

LENGTH = 510.0
FIRST_STEP = 25.0
SECOND_STEP = 305.0
SMALL_RADIUS = 4.0
MIDDLE_RADIUS = 7.0
END_RADIUS = 5.0
CUT_START_OFFSET = 25.0
CUT_DEPTH = 205.0
CUT_HALF_HEIGHT = 4.0
CUT_ARC_MID_OFFSET = 5.0
CUT_END_OFFSET = 3.0

shaft = s3d.revolve("RevolvedShaft", [(0, 0), (SMALL_RADIUS, 0), (SMALL_RADIUS, FIRST_STEP), (MIDDLE_RADIUS, FIRST_STEP), (MIDDLE_RADIUS, SECOND_STEP), (END_RADIUS, SECOND_STEP), (END_RADIUS, LENGTH), (0, LENGTH)])
shaft = s3d.transform(shaft, ry=90)
shaft = s3d.transform(shaft, x=-LENGTH / 2, z=END_RADIUS + (MIDDLE_RADIUS - END_RADIUS))
arc_center = CUT_ARC_MID_OFFSET - (CUT_ARC_MID_OFFSET ** 2 + CUT_HALF_HEIGHT ** 2 - CUT_END_OFFSET ** 2) / (2 * CUT_ARC_MID_OFFSET)
arc_radius = ((CUT_END_OFFSET - arc_center) ** 2 + CUT_HALF_HEIGHT ** 2) ** 0.5
start_angle = -math.degrees(math.atan2(CUT_HALF_HEIGHT, CUT_END_OFFSET - arc_center))
end_angle = -start_angle
cut_profile = s3d.poly([s3d.arc(center=(arc_center, 0), r=arc_radius, start=start_angle, end=end_angle), s3d.arc(center=(-arc_center, 0), r=arc_radius, start=180-end_angle, end=180-start_angle)])
cutter = s3d.extrude("CutProfile", cut_profile, CUT_DEPTH)
cutter = s3d.at(cutter, z=LENGTH - CUT_START_OFFSET - CUT_DEPTH)
cutter = s3d.transform(cutter, ry=90)
cutter = s3d.transform(cutter, x=-LENGTH / 2, z=END_RADIUS + (MIDDLE_RADIUS - END_RADIUS))
s3d.cut(shaft, cutter)