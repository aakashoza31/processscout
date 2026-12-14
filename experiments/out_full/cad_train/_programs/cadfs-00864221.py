import sand3d as s3d

X_MIN = -49.24
X_MAX = 55.48
PLATE_Y_BACK = -48.58
AXIS_Y = -40.21
PLATE_HEIGHT = 25.4
BARREL_RADIUS = AXIS_Y - PLATE_Y_BACK
BORE_RADIUS = 4.17
KNUCKLE_GAP = 7.18
CUT_START_1 = -30.6
CUT_START_2 = -5.2
CUT_START_3 = 20.2
PLATE_LENGTH = X_MAX - X_MIN
PLATE_THICKNESS = AXIS_Y - PLATE_Y_BACK
X_CENTER = (X_MIN + X_MAX) / 2

plate = s3d.box("Hinge plate", PLATE_LENGTH, PLATE_THICKNESS, PLATE_HEIGHT)
plate = s3d.at(plate, y=-PLATE_THICKNESS / 2)

def barrel_section(name, x_start, x_end):
    barrel = s3d.cylinder(name, 2 * BARREL_RADIUS, x_end - x_start)
    return s3d.at(barrel, x=x_start - X_CENTER, z=PLATE_HEIGHT, ry=90)

plate = s3d.join(plate, barrel_section("Barrel section 1", X_MIN, CUT_START_1))
plate = s3d.join(plate, barrel_section("Barrel section 2", CUT_START_1 + KNUCKLE_GAP, CUT_START_2))
plate = s3d.join(plate, barrel_section("Barrel section 3", CUT_START_2 + KNUCKLE_GAP, CUT_START_3))
plate = s3d.join(plate, barrel_section("Barrel section 4", CUT_START_3 + KNUCKLE_GAP, X_MAX))

bore = s3d.cylinder("Axial bore", 2 * BORE_RADIUS, PLATE_LENGTH + 2)
bore = s3d.at(bore, x=-PLATE_LENGTH / 2 - 1, z=PLATE_HEIGHT, ry=90)
plate = s3d.cut(plate, bore)