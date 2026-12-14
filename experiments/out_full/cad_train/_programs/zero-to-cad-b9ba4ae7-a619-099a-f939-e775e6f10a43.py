import sand3d as s3d

EXTRUSION = 5

body = s3d.extrude("ExtrudedPolyline", s3d.poly([(10, -2.5), (11, 2.5), (10, 7.5), (0, 7.5), (-10, 7.5), (-11, 2.5), (-10, -2.5), (-10, -7.5)]), EXTRUSION)