import sand3d as s3d

BODY_DIAMETER = 60
BODY_HEIGHT = 30
CENTRAL_HOLE_DIAMETER = 12
GRIP_WIDTH = 15
GRIP_DEPTH = 8
GRIP_LENGTH = 35
OUTER_CHAMFER = 2
INNER_CHAMFER = 0.8
MOUNT_HOLE_DIAMETER = 4
MOUNT_HOLE_SPACING = 25
MOUNT_HOLE_OFFSET = 5

body = s3d.cylinder("Body", BODY_DIAMETER, BODY_HEIGHT)
s3d.chamfer(body, OUTER_CHAMFER, edges="top", angle=45)
s3d.hole(body, CENTRAL_HOLE_DIAMETER)
s3d.chamfer(body, INNER_CHAMFER, edges="top", angle=45)
grip = s3d.at(s3d.box("Grip recess", GRIP_DEPTH, GRIP_LENGTH, GRIP_WIDTH), x=BODY_DIAMETER / 2 - GRIP_DEPTH / 2, y=BODY_HEIGHT / 2 - GRIP_LENGTH / 2, z=BODY_HEIGHT - GRIP_WIDTH / 2)
s3d.cut(body, grip)
mount_tool = s3d.at(s3d.cylinder("Mount hole tool", MOUNT_HOLE_DIAMETER, BODY_DIAMETER + 2 * (OUTER_CHAMFER + INNER_CHAMFER + 1)), x=0, y=MOUNT_HOLE_OFFSET, z=BODY_HEIGHT - MOUNT_HOLE_SPACING / 2, ry=90)
s3d.cut(body, mount_tool)