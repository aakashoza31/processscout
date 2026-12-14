import sand3d as s3d

OUTER_RADIUS = 22.225
ROUND_HOLE_RADIUS = 3.81
D_HOLE_RADIUS = 3.81
ROUND_HOLE_Y = 12.7
D_HOLE_CHORD_Y = 1.905
EXTRUSION_DEPTH = 5.08
EXTRUSION_OFFSET = 25.4

part = s3d.cylinder("Part", OUTER_RADIUS * 2, EXTRUSION_DEPTH)
s3d.hole(part, ROUND_HOLE_RADIUS * 2, on=(0, ROUND_HOLE_Y))
d_profile = s3d.poly([(-3.3, 1.905), s3d.arc(center=(0, 0), r=D_HOLE_RADIUS, start=150, end=390), (3.3, 1.905)])
d_hole = s3d.extrude("D hole tool", d_profile, EXTRUSION_DEPTH)
s3d.cut(part, d_hole)
s3d.at(part, z=EXTRUSION_OFFSET)