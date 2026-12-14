import sand3d as s3d

OUTER_DIAMETER = 6.10
INNER_DIAMETER = 5.10
CENTER_HOLE_DIAMETER = 0.80
OVERALL_DEPTH = 3.5
FLOOR_DEPTH = 3.0

body = s3d.cylinder("body", OUTER_DIAMETER, OVERALL_DEPTH)
s3d.pocket(body, s3d.circle(INNER_DIAMETER), depth=OVERALL_DEPTH - FLOOR_DEPTH, on=body.face("top"))
s3d.hole(body, CENTER_HOLE_DIAMETER)

# Floor aperture sketch outlines (x, y), rounded to 0.01 mm.
top_profile = [(-0.55, 1.19), (0.0, 1.75), (0.55, 1.19), (0.0, 0.64)]
left_profile = [(-1.62, 0.0), (-1.06, 0.56), (-0.51, 0.0), (-1.06, -0.56)]
bottom_profile = [(-0.54, -1.16), (-0.02, -0.60), (0.54, -1.13), (0.02, -1.68)]
right_profile = [(0.56, 0.0), (1.15, 0.59), (1.74, 0.0), (1.15, -0.59)]
for profile in (top_profile, left_profile, bottom_profile, right_profile):
    tool = s3d.extrude("profile cutter", s3d.poly(profile), OVERALL_DEPTH + 2.0)
    s3d.cut(body, s3d.at(tool, z=-1.0))