import sand3d as s3d
import math
BODY_WIDTH = 50.0
BODY_HEIGHT = 50.0
BODY_DEPTH = 40.0
ROOF_CHAMFER = 20.0
CUT_DEPTH = 2.0
body = s3d.extrude("MainBody", s3d.poly([(-25, 0), (25, 0), (25, 20), (5, 40), (-25, 40)]), BODY_WIDTH, on=s3d.Frame((-25, 0, 0), normal=(1, 0, 0), up=(0, 0, 1)))
front_upper = s3d.at(s3d.box("FrontUpperPocket", 20, 22, 4), x=-4, y=10, z=-1)
s3d.cut(body, front_upper)
front_lower = s3d.at(s3d.box("FrontLowerPocket", 24, 8, 4), x=8, y=-16, z=-1)
s3d.cut(body, front_lower)
pad = s3d.at(s3d.box("TopRaisedPad", 18, 8, 1), x=0, y=-15, z=40)
s3d.join(body, pad)
detail = s3d.at(s3d.box("SmallRaisedDetail", 8, 5, 1), x=0, y=-11.5, z=0)
s3d.join(body, detail)