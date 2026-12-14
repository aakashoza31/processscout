import sand3d as s3d

EXTRUSION_DEPTH = 15.24

# Outer and inner corners of the skewed frame, translated to centre its bounding box.
OUTER_CORNERS = [(-159.55, -450.30), (159.55, -283.68), (159.55, 450.30), (-159.55, 283.68)]
INNER_CORNERS = [(-140.50, -418.86), (140.50, -272.14), (140.50, 418.86), (-140.50, 272.14)]

frame = s3d.extrude("ExtrudedFrame", s3d.poly(OUTER_CORNERS), EXTRUSION_DEPTH)
opening = s3d.extrude("opening", s3d.poly(INNER_CORNERS), EXTRUSION_DEPTH)
s3d.cut(frame, opening)