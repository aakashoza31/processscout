import sand3d as s3d

DEPTH = 1

# OUTLINE vertices are the source sketch points translated by its bounding-box centre.
OUTLINE = [(-3.77, 0.54), (-11.84, 9.33), (11.84, 0.54), (-8.97, -9.33)]
plate = s3d.extrude("ExtrudedSketch", s3d.poly(OUTLINE), DEPTH)
