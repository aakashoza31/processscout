import sand3d as s3d
PLATE_WIDTH = 40.0
PLATE_THICKNESS = 10.0
RIDGE_WIDTH = 8.0
RIDGE_HEIGHT = 3.0
ARM_LENGTH = 30.0
ARM_WIDTH = 12.0
CHAMFER_DISTANCE = 0.3
base = s3d.box("base", PLATE_WIDTH, PLATE_WIDTH, PLATE_THICKNESS)
ridge = s3d.at(s3d.box("ridge", RIDGE_WIDTH, PLATE_WIDTH, RIDGE_HEIGHT), z=PLATE_THICKNESS)
s3d.join(base, ridge)
arm = s3d.at(s3d.box("arm", ARM_LENGTH, ARM_WIDTH, PLATE_THICKNESS), x=PLATE_WIDTH / 2 + ARM_LENGTH / 2 - ARM_WIDTH / 2)
other_arm = s3d.transform(s3d.copy(arm), mirror="x")
y_arm = s3d.at(s3d.box("y arm", ARM_WIDTH, ARM_LENGTH, PLATE_THICKNESS), y=PLATE_WIDTH / 2 + ARM_LENGTH / 2 - ARM_WIDTH / 2)
other_y_arm = s3d.transform(s3d.copy(y_arm), mirror="y")
s3d.join(base, arm, other_arm, y_arm, other_y_arm)
s3d.chamfer(base, CHAMFER_DISTANCE, edges="bottom")