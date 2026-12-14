import sand3d as s3d

HALF_LENGTH = 96.4
HALF_WIDTH = 35.9
PLATE_THICKNESS = 2.4
TOOTH_PITCH = 33.0
TOOTH_DROP = 17.5
FLAT_HALF_WIDTH = 3.9
TOOTH_END = 82.5
HOLE_RADIUS = 0.45
HOLE_X = 89.0
HOLE_Y = 30.0

plate = s3d.box("Plate", 2 * HALF_LENGTH, 2 * HALF_WIDTH, PLATE_THICKNESS)
s3d.at(plate, z=TOOTH_DROP)
teeth_profile = s3d.poly([
    (-TOOTH_END, 0),
    (-69.9, 0), (-62.1, 0), (-49.5, TOOTH_DROP),
    (-36.9, 0), (-29.1, 0), (-16.5, TOOTH_DROP),
    (-3.9, 0), (3.9, 0), (16.5, TOOTH_DROP),
    (29.1, 0), (36.9, 0), (49.5, TOOTH_DROP),
    (62.1, 0), (69.9, 0), (82.5, TOOTH_DROP),
    (TOOTH_END, TOOTH_DROP), (-TOOTH_END, TOOTH_DROP),
])
teeth = s3d.extrude("Underside teeth", teeth_profile, 2 * HALF_WIDTH, both=True)
s3d.transform(teeth, rx=90)
s3d.join(plate, teeth)
s3d.hole(plate, 2 * HOLE_RADIUS, depth=PLATE_THICKNESS, on=[(-HOLE_X, HOLE_Y), (HOLE_X, HOLE_Y)])