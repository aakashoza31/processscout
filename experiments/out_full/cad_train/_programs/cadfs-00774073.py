import sand3d as s3d

PLATE_WIDTH = 105.38
PLATE_DEPTH = 52.0
THICKNESS = 7.0
HOLE_RADIUS = 11.025
HOLE_DIAMETER = 2 * HOLE_RADIUS

# Rounded-to-0.01 mm source profile vertices shifted by the bounding-box centre.
left_profile = s3d.poly([
    (-52.69, 15.0), (-52.69, -15.0), (-42.17, -15.0),
    (-28.65, -26.00), (-13.92, -15.0), (1.11, -15.0),
    (1.11, 15.0), (-13.92, 15.0), (-28.65, 25.10), (-42.17, 15.0),
])
# Rounded-to-0.01 mm source profile vertices shifted by the bounding-box centre.
right_profile = s3d.poly([
    (52.69, -15.0), (42.17, -15.0), (28.65, -25.10),
    (13.92, -15.0), (-1.11, -15.0), (-1.11, 15.0),
    (13.92, 15.0), (28.65, 26.0), (42.17, 15.0), (52.69, 15.0),
])
left_plate = s3d.extrude("left_plate", left_profile, THICKNESS)
right_plate = s3d.extrude("right_plate", right_profile, THICKNESS)
plate = s3d.join(left_plate, right_plate)
# Rounded-to-0.01 mm hole centres shifted by the bounding-box centre.
s3d.hole(plate, HOLE_DIAMETER, on=[(-28.65, 0.45), (28.65, -0.45), (-0.15, -0.45)])