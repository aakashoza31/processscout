import sand3d as s3d

OUTER_WIDTH = 88.9
OUTER_DEPTH = 63.5
FRAME_DEPTH = 25.4
OPENING_WIDTH = 64.69
OPENING_DEPTH = 39.44
FLOOR_DEPTH = 7.62
FEATURE_DEPTH = 19.05

frame = s3d.box("ParametricSolid", OUTER_WIDTH, OUTER_DEPTH, FRAME_DEPTH)
# Tool and floor placements are their source centres measured from the outer-frame centre.
opening = s3d.at(s3d.box("opening_tool", OPENING_WIDTH, OPENING_DEPTH, FRAME_DEPTH + 2), x=-0.95, y=0.17, z=-1)
s3d.cut(frame, opening)
floor = s3d.at(s3d.box("floor", 64.97, 38.87, FLOOR_DEPTH), x=-0.95, y=0.17)
s3d.join(frame, floor)
# Feature outlines: source XY points translated by the outer-frame centre, in millimetres.
f4 = [(-26.76, 10.52), (-6.90, 10.52), (-6.90, 2.01), (-13.43, 2.01), (-13.43, -14.16), (-20.81, -14.16), (-20.81, 2.01), (-26.76, 2.01)]
f6 = [(4.16, 10.24), (10.12, 10.24), (10.12, -6.50), (22.89, -6.50), (22.89, -13.59), (4.16, -13.59)]
a = s3d.at(s3d.extrude("feature_1", s3d.poly(f4), FEATURE_DEPTH), z=FLOOR_DEPTH)
b = s3d.at(s3d.extrude("feature_2", s3d.poly(f6), FEATURE_DEPTH), z=FLOOR_DEPTH)
s3d.join(frame, a, b)