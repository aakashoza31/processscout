import sand3d as s3d

HANDLE_LENGTH = 80.0
HANDLE_WIDTH = 30.0
HANDLE_HEIGHT = 15.0
FILLET_RADIUS = 3.0
FILLET_SEGMENTS = 8

handle = s3d.box("handle", HANDLE_LENGTH, HANDLE_WIDTH, HANDLE_HEIGHT)
s3d.at(handle, x=0, y=0, z=0)
s3d.soften(handle, FILLET_RADIUS, angle=30)