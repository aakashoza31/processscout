import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 60.0
BASE_THICKNESS = 5.0
MARGIN = 10.0
FRAME_THICKNESS = 4.0
FRAME_HEIGHT = 12.0
RIB_WIDTH = 4.0
RIB_LENGTH = 20.0
RIB_HEIGHT = 2.0
RIB_OFFSET = 12.0
SCREW_DIAMETER = 4.0
COUNTERSINK_ANGLE = 82.0
COUNTERSINK_DIAMETER = 6.0

plate = s3d.extrude("base_and_frame", s3d.rect(BASE_LENGTH, BASE_WIDTH), BASE_THICKNESS)
screw_frames = [s3d.Frame((-20.0, -15.0, 0)), s3d.Frame((-20.0, 0.0, 0)), s3d.Frame((-20.0, 15.0, 0)), s3d.Frame((20.0, -10.0, 0)), s3d.Frame((20.0, 5.0, 0)), s3d.Frame((20.0, 20.0, 0))]
s3d.hole(plate, SCREW_DIAMETER, on=screw_frames)