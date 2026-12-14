import sand3d as s3d

END_RADIUS = 4
STRAIGHT_LENGTH = 21.806
EXTRUSION_DEPTH = 7

capsule = s3d.extrude("Capsule", s3d.poly([(0, 0), (STRAIGHT_LENGTH, 0), s3d.arc(center=(STRAIGHT_LENGTH, END_RADIUS), r=END_RADIUS, start=-90, end=90), (0, 2 * END_RADIUS), s3d.arc(center=(0, END_RADIUS), r=END_RADIUS, start=90, end=270)]), EXTRUSION_DEPTH)