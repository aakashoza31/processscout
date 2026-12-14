import sand3d as s3d

EXTRUSION_DEPTH = 2.2

# Outline vertices in millimetres, rounded to 0.01 from the source sketch.
OUTLINE = [(8.43, 14.73), (16.97, 0.07), (8.54, -14.67), (-8.43, -14.73), (-16.97, -0.07), (-8.54, 14.67)]

plate = s3d.extrude("ExtrudedProfile", s3d.poly(OUTLINE), EXTRUSION_DEPTH)