import sand3d as s3d

ARM_LENGTH = 80.0
ARM_HEIGHT = 20.0
ARM_THICKNESS = 8.0
MOUNT_TAB_LENGTH = 15.0
MOUNT_TAB_HEIGHT = 10.0
RIB_WIDTH = 5.0
RIB_HEIGHT = 4.0
RIB_DEPTH = 2.0
RIB_SPACING = 12.0
HOLE_DIAMETER = 6.0
HOLE_OFFSET_X = 60.0
HOLE_OFFSET_Y = 0.0
CHAMFER_SIZE = 0.8

plate = s3d.at(s3d.extrude("solid", s3d.poly([(-40.0,-15.0),(40.0,-15.0),(40.0,5.0),(0.0,5.0),(0.0,15.0),(-15.0,15.0),(-15.0,5.0),(-40.0,5.0)], chamfer=CHAMFER_SIZE), ARM_THICKNESS), z=RIB_DEPTH)
ribs = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_HEIGHT, RIB_DEPTH), on=s3d.grid(5, 1, RIB_SPACING).move(x=5.0, y=-5.0))
s3d.join(plate, ribs)