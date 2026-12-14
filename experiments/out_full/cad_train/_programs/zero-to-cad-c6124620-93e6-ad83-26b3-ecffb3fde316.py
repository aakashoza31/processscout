import sand3d as s3d

BASE_WIDTH = 80.0
BASE_DEPTH = 60.0
BASE_THICKNESS = 6.0
RAISED_HEIGHT = 12.0
FRAME_THICKNESS = 4.0
CHAMFER_SIZE = 0.5
SCREW_HOLE_DIAMETER = 5.0

plate = s3d.box("U-frame plate", BASE_WIDTH, BASE_DEPTH, BASE_THICKNESS)
walls = s3d.box("side wall", FRAME_THICKNESS, BASE_DEPTH, RAISED_HEIGHT)
walls = s3d.at(walls, x=-(BASE_WIDTH / 2 - FRAME_THICKNESS / 2), z=BASE_THICKNESS)
other_side = s3d.at(s3d.copy(walls), x=BASE_WIDTH / 2 - FRAME_THICKNESS / 2)
rear = s3d.box("rear wall", BASE_WIDTH - 2 * FRAME_THICKNESS, FRAME_THICKNESS, RAISED_HEIGHT)
rear = s3d.at(rear, y=BASE_DEPTH / 2 - FRAME_THICKNESS / 2, z=BASE_THICKNESS)
s3d.join(plate, walls, other_side, rear)
s3d.chamfer(plate, CHAMFER_SIZE, angle=45)
s3d.hole(plate, SCREW_HOLE_DIAMETER, on=s3d.grid(2, 3, BASE_WIDTH - FRAME_THICKNESS, 20).move(y=0))