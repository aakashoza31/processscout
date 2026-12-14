import sand3d as s3d

CIRCLE_RADIUS = 19.05
ELLIPSE_MAJOR_RADIUS = 38.1
ELLIPSE_MINOR_RADIUS = 4.33
HEIGHT = 25.4
SHELL_THICKNESS = 2.54

outer = s3d.extrude("outer", s3d.circle(CIRCLE_RADIUS * 2), HEIGHT)
ellipse = s3d.extrude("outer ellipse", s3d.ellipse(ELLIPSE_MAJOR_RADIUS * 2, ELLIPSE_MINOR_RADIUS * 2), HEIGHT)
s3d.join(outer, ellipse)
inner_circle = CIRCLE_RADIUS - SHELL_THICKNESS
inner_major = ELLIPSE_MAJOR_RADIUS - SHELL_THICKNESS
inner_minor = ELLIPSE_MINOR_RADIUS - SHELL_THICKNESS
cavity_depth = HEIGHT - SHELL_THICKNESS + 0.01
inner = s3d.at(s3d.extrude("inner", s3d.circle(inner_circle * 2), cavity_depth), z=SHELL_THICKNESS)
inner_ellipse = s3d.at(s3d.extrude("inner ellipse", s3d.ellipse(inner_major * 2, inner_minor * 2), cavity_depth), z=SHELL_THICKNESS)
s3d.join(inner, inner_ellipse)
s3d.cut(outer, inner)