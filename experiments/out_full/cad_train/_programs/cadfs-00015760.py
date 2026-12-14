import sand3d as s3d

OUTER_RADIUS = 7.57
LOWER_HEIGHT = 25.4
UPPER_HEIGHT = 9.525
TOTAL_HEIGHT = LOWER_HEIGHT + UPPER_HEIGHT
LOWER_BORE_RADIUS = 2.5
UPPER_BORE_RADIUS = 2.15
SIDE_HOLE_RADIUS = 1.7272

body = s3d.cylinder("Parametric solid", 2 * OUTER_RADIUS, TOTAL_HEIGHT)
s3d.hole(body, 2 * LOWER_BORE_RADIUS, depth=LOWER_HEIGHT)
s3d.hole(body, 2 * UPPER_BORE_RADIUS, depth=UPPER_HEIGHT)
radial_length = OUTER_RADIUS + LOWER_BORE_RADIUS + 2 * SIDE_HOLE_RADIUS
radial_tool = s3d.cylinder("Radial hole tool", 2 * SIDE_HOLE_RADIUS, radial_length)
radial_frames = [s3d.Frame((0, 0, 12.7), normal=(1, 0, 0), up=(0, 0, 1)), s3d.Frame((0, 0, 30.1625), normal=(1, 0, 0), up=(0, 0, 1))]
radial_tools = s3d.at(radial_tool, on=radial_frames)
s3d.cut(body, radial_tools)