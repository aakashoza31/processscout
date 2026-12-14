import sand3d as s3d

LENGTH = 80.0
OUTER_DIAMETER = 20.0
COLLAR_LENGTH = 10.0
COLLAR_DIAMETER = 30.0
GROOVE_WIDTH = 6.0
GROOVE_DEPTH = 3.0
FILLET_RADIUS = 0.6
MOUNT_HOLE_DIAMETER = 4.0
MOUNT_HOLE_SPACING = 30.0
MOUNT_HOLE_OFFSET = 15.0
CHAMFER_SIZE = 0.5

shaft = s3d.at(s3d.cylinder("shaft", OUTER_DIAMETER, LENGTH), z=COLLAR_LENGTH)
bottom_collar = s3d.cylinder("bottom collar", COLLAR_DIAMETER, COLLAR_LENGTH)
top_collar = s3d.at(s3d.cylinder("top collar", COLLAR_DIAMETER, COLLAR_LENGTH), z=LENGTH + COLLAR_LENGTH)
shaft = s3d.join(shaft, bottom_collar, top_collar)
s3d.chamfer(shaft, CHAMFER_SIZE)

groove_tool = s3d.at(s3d.box("groove cutter", GROOVE_DEPTH + CHAMFER_SIZE, GROOVE_WIDTH, LENGTH), x=COLLAR_DIAMETER / 2 - GROOVE_DEPTH / 2, z=LENGTH / 2 - COLLAR_LENGTH + COLLAR_LENGTH)
s3d.cut(shaft, groove_tool)
s3d.fillet(shaft, FILLET_RADIUS)
s3d.hole(shaft, MOUNT_HOLE_DIAMETER, on=[(0, 0)])