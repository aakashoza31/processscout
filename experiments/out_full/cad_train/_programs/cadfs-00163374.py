import sand3d as s3d
MAIN_RADIUS = 34.29
FLANGE_RADIUS = 46.99
BORE_DIAMETER = 60.96
UPPER_LENGTH = 558.8
LOWER_LENGTH = 241.3
FLANGE_THICKNESS = 16.764
BORE_CLEARANCE = 0.001
upper = s3d.cylinder("Upper barrel", MAIN_RADIUS * 2, UPPER_LENGTH)
lower = s3d.at(s3d.cylinder("Lower barrel", MAIN_RADIUS * 2, LOWER_LENGTH), z=-LOWER_LENGTH)
flange = s3d.at(s3d.cylinder("Shoulder flange", FLANGE_RADIUS * 2, FLANGE_THICKNESS), z=-FLANGE_THICKNESS)
part = s3d.join(upper, lower, flange)
s3d.hole(part, BORE_DIAMETER, depth=UPPER_LENGTH + BORE_CLEARANCE, on=(0, 0, UPPER_LENGTH))
s3d.at(part, x=0, y=0, z=0)