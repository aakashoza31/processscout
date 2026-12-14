import sand3d as s3d

INLET_RADIUS = 20.0
OUTLET_WIDTH = 40.0
OUTLET_HEIGHT = 30.0
TOTAL_LENGTH = 80.0

MID1_WIDTH = INLET_RADIUS * 2 * (1 - 0.25) + OUTLET_WIDTH * 0.25
MID1_HEIGHT = INLET_RADIUS * 2 * (1 - 0.25) + OUTLET_HEIGHT * 0.25
MID2_RADIUS = INLET_RADIUS * (1 - 0.5) + (OUTLET_WIDTH / 2) * 0.5
MID3_WIDTH = INLET_RADIUS * 2 * (1 - 0.75) + OUTLET_WIDTH * 0.75
MID3_HEIGHT = INLET_RADIUS * 2 * (1 - 0.75) + OUTLET_HEIGHT * 0.75

inlet = s3d.circle(INLET_RADIUS * 2)
section1 = s3d.rect(MID1_WIDTH, MID1_HEIGHT)
section2 = s3d.circle(MID2_RADIUS * 2)
section3 = s3d.rect(MID3_WIDTH, MID3_HEIGHT)
outlet = s3d.rect(OUTLET_WIDTH, OUTLET_HEIGHT)
housing = s3d.loft("Housing", s3d.at(inlet, z=0), s3d.at(section1, z=TOTAL_LENGTH * 0.25), s3d.at(section2, z=TOTAL_LENGTH * 0.5), s3d.at(section3, z=TOTAL_LENGTH * 0.75), s3d.at(outlet, z=TOTAL_LENGTH), follow=True)