import sand3d as s3d

MOUNT_LENGTH = 80.0
START_WIDTH = 20.0
END_WIDTH = 70.0
START_HEIGHT = 10.0
END_HEIGHT = 30.0
STEP_HEIGHT = 5.0
CHAMFER_DISTANCE = 1.0
RIB_THICKNESS = 5.0
RIB_HEIGHT = 3.0

body = s3d.loft("CarriageMountBody",
    s3d.at(s3d.rect(START_WIDTH, START_HEIGHT), z=0),
    s3d.at(s3d.rect(END_WIDTH, END_HEIGHT), z=MOUNT_LENGTH))
rib = s3d.at(s3d.box("CarriageMountRib", END_WIDTH * 0.8, RIB_THICKNESS, RIB_HEIGHT), z=MOUNT_LENGTH / 2)
s3d.join(body, rib)
s3d.chamfer(body, CHAMFER_DISTANCE, edges="all", angle=45)