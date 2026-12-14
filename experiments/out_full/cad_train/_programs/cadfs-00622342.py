import sand3d as s3d

EXTRUSION_DEPTH = 167.64

# Six measured vertices of the source sketch, in millimetres, rounded to 0.01.
SKETCH_OUTLINE = [(41.64, -23.77), (0.23, -47.95), (-41.41, -24.18), (-41.64, 23.77), (-0.23, 47.95), (41.41, 24.18)]
profile = s3d.poly(SKETCH_OUTLINE)
s3d.extrude("ExtrudedSketch", profile, EXTRUSION_DEPTH)