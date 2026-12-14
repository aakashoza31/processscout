import sand3d as s3d

PLATE_RADIUS = 30.1625
PLATE_THICKNESS = 3.175
HOLE_RADIUS = 2.54

# Rounded-to-0.01 explicit sketch points: endpoints and through-points of the arcs.
NOTCH_START = (-22.19, 20.43)
NOTCH_END = (-3.47, 29.96)
OUTER_ARC_MID = (13.68, -26.88)
NOTCH_ARC_MID = (-10.98, 21.57)
# Rounded-to-0.01 coordinates of the three through-hole centres.
HOLE_CENTERS = [(15.06, -0.79), (-8.22, -12.65), (-6.84, 13.44)]

plate = s3d.extrude("Plate", s3d.poly([NOTCH_START, s3d.arc(through=OUTER_ARC_MID, to=NOTCH_END), s3d.arc(through=NOTCH_ARC_MID, to=NOTCH_START)]), PLATE_THICKNESS)
s3d.hole(plate, HOLE_RADIUS * 2, on=HOLE_CENTERS)