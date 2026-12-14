import sand3d as s3d
import math
END_SPACING = 127.0
END_RADIUS = 38.1
HOLE_RADIUS = 15.49
BASE_THICKNESS = 25.4
BOSS_HEIGHT = 25.4
ARC_X = 11.67
ARC_Y = 10.18
NECK_X = 26.46
NECK_HALF_WIDTH = ARC_Y

link = s3d.extrude("Link", s3d.slot(END_SPACING + 2 * END_RADIUS, 2 * END_RADIUS), BASE_THICKNESS)
s3d.hole(link, 2 * HOLE_RADIUS, on=(-END_SPACING / 2, 0))
boss = s3d.at(s3d.cylinder("RaisedEnd", 2 * END_RADIUS, BOSS_HEIGHT), x=END_SPACING / 2, z=BASE_THICKNESS)
s3d.join(link, boss)
start = math.degrees(math.atan2(ARC_Y, ARC_X))
d_profile = s3d.poly([s3d.arc(center=(0, 0), r=HOLE_RADIUS, start=360-start, end=360+start), (NECK_X, NECK_HALF_WIDTH), (NECK_X, -NECK_HALF_WIDTH)])
d_tool = s3d.at(s3d.extrude("DOpeningTool", d_profile, BASE_THICKNESS + BOSS_HEIGHT + 2), x=END_SPACING / 2, z=-1)
s3d.cut(link, d_tool)
