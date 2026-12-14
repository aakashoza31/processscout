import sand3d as s3d
OUTER_DIAMETER = 80.0
INNER_DIAMETER = 30.0
THICKNESS = 5.0
INNER_FILLET = 2.0
washer = s3d.extrude("FilletedWasher", s3d.circle(OUTER_DIAMETER), THICKNESS)
s3d.hole(washer, INNER_DIAMETER)
s3d.fillet(washer, INNER_FILLET, edges="top bottom")