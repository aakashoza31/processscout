import sand3d as s3d

PLATE_HALF_LENGTH = 1165.0
PLATE_LENGTH = 2.0 * PLATE_HALF_LENGTH
PLATE_HEIGHT = 900.0
PLATE_THICKNESS = 30.0
END_REFERENCE = 1135.0
END_EXTENSION = 65.0
END_OUTER = PLATE_HALF_LENGTH + END_EXTENSION
MOUNT_BAND_WIDTH = 30.0
MOUNT_BAND_DEPTH = 65.0
MOUNT_BAND_LOW_A = 140.0
MOUNT_BAND_HIGH_A = 150.0
MOUNT_BAND_LOW_B = 740.0
MOUNT_BAND_HIGH_B = 750.0
BROAD_BAND_DEPTH = 25.0
BROAD_BAND_LOW_A = 0.0
BROAD_BAND_HIGH_A = 30.0
BROAD_BAND_LOW_B = 390.0
BROAD_BAND_HIGH_B = 420.0
BROAD_BAND_LOW_C = 770.0
BROAD_BAND_HIGH_C = 800.0
FLANGE_X0 = 15.0
FLANGE_X1 = 16.5
FLANGE_LOW = 0.0
FLANGE_HIGH = 800.0

plate = s3d.box("main_plate", PLATE_LENGTH, PLATE_THICKNESS, PLATE_HEIGHT)

def mounting_ears(low, high):
    ear = s3d.box("mount_ear", END_EXTENSION, MOUNT_BAND_DEPTH, high - low)
    ear = s3d.at(ear, x=PLATE_HALF_LENGTH + END_EXTENSION / 2.0, z=low)
    other = s3d.transform(s3d.copy(ear), mirror="x")
    return [ear, other]

band_a = s3d.at(s3d.box("broad_band_a", 2.0 * END_REFERENCE, BROAD_BAND_DEPTH, BROAD_BAND_HIGH_A - BROAD_BAND_LOW_A), z=BROAD_BAND_LOW_A)
band_b = s3d.at(s3d.box("broad_band_b", 2.0 * END_REFERENCE, BROAD_BAND_DEPTH, BROAD_BAND_HIGH_B - BROAD_BAND_LOW_B), z=BROAD_BAND_LOW_B)
band_c = s3d.at(s3d.box("broad_band_c", 2.0 * END_REFERENCE, BROAD_BAND_DEPTH, BROAD_BAND_HIGH_C - BROAD_BAND_LOW_C), z=BROAD_BAND_LOW_C)
s3d.join(plate, band_a, band_b, band_c)

ears_a = mounting_ears(MOUNT_BAND_LOW_A, MOUNT_BAND_HIGH_A)
ears_b = mounting_ears(MOUNT_BAND_LOW_B, MOUNT_BAND_HIGH_B)
s3d.join(plate, ears_a, ears_b)

flange = s3d.box("central_flange", FLANGE_X1 - FLANGE_X0, PLATE_THICKNESS, FLANGE_HIGH - FLANGE_LOW)
flange = s3d.at(flange, x=(FLANGE_X0 + FLANGE_X1) / 2.0, z=FLANGE_LOW)
s3d.join(plate, flange)