import sand3d as s3d

BAR_WIDTH = 19.05
BAR_HEIGHT = 50.8
BAR_LENGTH = 590.55
END_CUT_DEPTH = 9.525
END_CUT_OFFSET = 285.75
END_RADIUS = 4.7625

central_length = 2 * END_CUT_OFFSET
bar = s3d.at(s3d.box("Bar", BAR_WIDTH, BAR_HEIGHT, central_length), z=END_CUT_DEPTH)
pins = s3d.at(s3d.cylinder("End pin", 2 * END_RADIUS, END_CUT_DEPTH), on=[s3d.Frame((0, 0, 0)), s3d.Frame((0, 0, BAR_LENGTH - END_CUT_DEPTH))])
s3d.join(bar, pins)