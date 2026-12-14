import sand3d as s3d

BAR_LENGTH = 120.0
BAR_WIDTH = 10.0
BAR_THICKNESS = 5.0
BAR_OFFSET_Y = 30.16
BAR_OFFSET_X = 27.65
LEG_SPACING = 30.0
LEG_RADIUS = 2.0
LEG_LENGTH = 35.0
LEG_COUNT_PER_SIDE = 2
CIRCLE_SEGMENTS = 48

plate = s3d.box("horizontal bar", BAR_LENGTH, BAR_WIDTH, BAR_THICKNESS)
plate = s3d.at(plate, y=-BAR_OFFSET_Y, z=LEG_LENGTH)
plate = s3d.join(plate, s3d.at(s3d.box("horizontal bar", BAR_LENGTH, BAR_WIDTH, BAR_THICKNESS), y=BAR_OFFSET_Y, z=LEG_LENGTH))
plate = s3d.join(plate, s3d.at(s3d.box("vertical bar", BAR_WIDTH, BAR_LENGTH, BAR_THICKNESS), x=-BAR_OFFSET_X, z=LEG_LENGTH))
plate = s3d.join(plate, s3d.at(s3d.box("vertical bar", BAR_WIDTH, BAR_LENGTH, BAR_THICKNESS), x=BAR_OFFSET_X, z=LEG_LENGTH))
legs = s3d.at(s3d.cylinder("leg", LEG_RADIUS * 2, LEG_LENGTH), on=s3d.grid(LEG_COUNT_PER_SIDE, LEG_COUNT_PER_SIDE, LEG_SPACING * 2, LEG_SPACING * 2))
s3d.join(plate, legs)