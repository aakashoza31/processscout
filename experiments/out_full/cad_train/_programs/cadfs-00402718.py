import sand3d as s3d

DEPTH = 5.08

# Sketch vertices in millimetres, recentered from the source front-plane outlines.
first_outline = [(-75.77, 73.67), (44.33, -78.24), (76.68, -77.77), (76.68, -68.59), (45.62, -69.04), (-70.72, 78.10)]
second_outline = [(75.10, 73.84), (-40.68, -78.53), (-76.78, -78.53), (-76.78, -70.83), (-44.53, -70.83), (69.09, 78.69)]

first = s3d.extrude("FirstProfile", s3d.poly(first_outline), DEPTH)
second = s3d.extrude("SecondProfile", s3d.poly(second_outline), DEPTH)
s3d.join(first, second)