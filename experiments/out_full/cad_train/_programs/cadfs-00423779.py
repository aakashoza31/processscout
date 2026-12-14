import sand3d as s3d

HALF_WIDTH = 240
HALF_LENGTH = 370
PLATE_WIDTH = 2 * HALF_WIDTH
PLATE_LENGTH = 2 * HALF_LENGTH
PLATE_THICKNESS = 15
GROOVE_DEPTH = 10
GROOVE_WIDTH = 44.5 - 35.5

plate = s3d.box("GroovedPlate", PLATE_WIDTH, PLATE_LENGTH, PLATE_THICKNESS)
groove_tool = s3d.box("GrooveCutter", GROOVE_WIDTH, PLATE_LENGTH, GROOVE_DEPTH)
positive_centers = [35.5 + GROOVE_WIDTH / 2, 75.5 + GROOVE_WIDTH / 2, 155.5 + GROOVE_WIDTH / 2, 195.5 + GROOVE_WIDTH / 2]
centers = [-value for value in positive_centers] + positive_centers
tools = [s3d.at(s3d.copy(groove_tool), x=x, z=PLATE_THICKNESS - GROOVE_DEPTH) for x in centers]
s3d.cut(plate, *tools)