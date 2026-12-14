import sand3d as s3d
OUTER_RADIUS = 3.0
INNER_RADIUS = 2.0
EXTENSION_X = -10.0
EXTENSION_BOTTOM_Y = -3.0
EXTENSION_TOP_Y = -1.0
EXTRUSION_DEPTH = 20.0
profile = s3d.poly([s3d.arc(center=(3.5, 0), r=OUTER_RADIUS, start=-90, end=199.47), (EXTENSION_X + 3.5, EXTENSION_TOP_Y), (EXTENSION_X + 3.5, EXTENSION_BOTTOM_Y)])
part = s3d.extrude("ExtrudedSketch", profile, EXTRUSION_DEPTH)
s3d.hole(part, INNER_RADIUS * 2, on=(3.5, 0))