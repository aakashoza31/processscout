import sand3d as s3d

OUTER_RADIUS = 19.05
RIM_INNER_RADIUS = 15.875
HUB_RADIUS = 4.52
BORE_RADIUS = 3.175
DEPTH = 12.7

body = s3d.extrude("rim", s3d.circle(OUTER_RADIUS * 2), DEPTH)
s3d.hole(body, RIM_INNER_RADIUS * 2)
hub = s3d.extrude("hub", s3d.circle(HUB_RADIUS * 2), DEPTH)
s3d.join(body, hub)
# Left radial spoke outline, sketch coordinates rounded to 0.01 mm.
left_spoke_outline = [(-15.65, 2.64), (0.0, 3.18), (0.0, -3.18), (-15.65, -2.64)]
left_spoke = s3d.extrude("left spoke", s3d.poly(left_spoke_outline), DEPTH)
# Upper-right radial spoke outline, sketch coordinates rounded to 0.01 mm.
upper_spoke_outline = [(0.0, 3.18), (10.48, 11.93), (13.63, 8.13), (3.18, 0.0)]
upper_spoke = s3d.extrude("upper spoke", s3d.poly(upper_spoke_outline), DEPTH)
# Lower-right radial spoke outline, sketch coordinates rounded to 0.01 mm.
lower_spoke_outline = [(0.0, -3.18), (9.47, -12.74), (12.59, -9.67), (3.18, 0.0)]
lower_spoke = s3d.extrude("lower spoke", s3d.poly(lower_spoke_outline), DEPTH)
s3d.join(body, left_spoke, upper_spoke, lower_spoke)
s3d.hole(body, BORE_RADIUS * 2)
