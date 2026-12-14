import sand3d as s3d
OUTER_RADIUS = 34
OUTER_CENTER_X = 26.69
OUTER_CENTER_Z = 8
HOLE_RADIUS = 5
HOLE_CENTER_X = 26.17
HOLE_CENTER_Z = 9.62
HOLE_LEFT_X = 21.12
HOLE_RIGHT_X = 31.3
HOLE_BOTTOM_Z = 5.74
HOLE_TOP_Z = 12.74
EXTRUSION_OFFSET = 25
BODY_DEPTH = 20
CUT_DEPTH = 69.9
body = s3d.extrude("Disk", s3d.circle(OUTER_RADIUS * 2), BODY_DEPTH, on=s3d.Frame((0, BODY_DEPTH/2, OUTER_RADIUS), normal=(0, -1, 0), up=(0, 0, 1)))
cut_frame = s3d.Frame((0, BODY_DEPTH/2 + CUT_DEPTH, OUTER_RADIUS), normal=(0, -1, 0), up=(0, 0, 1))
circle_cut = s3d.extrude("Circle opening", s3d.circle(HOLE_RADIUS * 2), CUT_DEPTH, on=cut_frame)
circle_cut = s3d.at(circle_cut, x=HOLE_CENTER_X-OUTER_CENTER_X, z=HOLE_CENTER_Z-OUTER_CENTER_Z)
rect_width = HOLE_RIGHT_X - HOLE_LEFT_X
rect_height = HOLE_TOP_Z - HOLE_BOTTOM_Z
rect_cut = s3d.extrude("Rect opening", s3d.rect(rect_width, rect_height), CUT_DEPTH, on=cut_frame)
rect_cut = s3d.at(rect_cut, x=(HOLE_LEFT_X+HOLE_RIGHT_X)/2-OUTER_CENTER_X, z=(HOLE_BOTTOM_Z+HOLE_TOP_Z)/2-OUTER_CENTER_Z)
s3d.join(circle_cut, rect_cut)
s3d.cut(body, circle_cut)