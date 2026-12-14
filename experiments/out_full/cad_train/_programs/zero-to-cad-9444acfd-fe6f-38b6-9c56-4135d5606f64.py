import sand3d as s3d

GEAR_LENGTH = 30.0
GEAR_DIAMETER = 40.0
TOOTH_HEIGHT = 5.0
TOOTH_PITCH = GEAR_LENGTH / 8.0

body = s3d.at(s3d.cylinder("Gear", GEAR_DIAMETER, GEAR_LENGTH), z=TOOTH_PITCH / 2)
tooth = s3d.at(s3d.box("Tooth", TOOTH_HEIGHT, 4.0, TOOTH_PITCH), x=GEAR_DIAMETER / 2 - TOOTH_HEIGHT / 2)
s3d.join(body, tooth)