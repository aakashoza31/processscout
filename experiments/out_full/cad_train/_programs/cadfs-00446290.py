import sand3d as s3d

LENGTH = 1000.0
# OUTLINE is the sketch perimeter, translated by its bounding-box centre (-103.92, 114.28).
OUTLINE = [(-78.48, 104.46), (-129.36, 18.36), (-104.46, -78.48), (-18.36, -129.36), (78.48, -104.46), (129.36, -18.36), (104.46, 78.48), (18.36, 129.36)]

solid = s3d.extrude("Extruded solid", s3d.poly(OUTLINE), LENGTH)