import sand3d as s3d

BASE_RADIUS = 40.0
HEAD_HEIGHT = 30.0
WALL_THICKNESS = 5.0
SPLIT_ANGLE_DEG = 30.0
SPLIT_GAP_WIDTH = 2.0
RELIEF_WIDTH = 20.0
RELIEF_DEPTH = 10.0
RELIEF_GAP = 2.0
PORT_DIAMETER = 12.0
PORT_DEPTH = 15.0
PORT_ANGLE_DEG = 90.0
CHAMFER_SIZE = 1.0

head = s3d.tube("head", 2 * BASE_RADIUS, 2 * (BASE_RADIUS - WALL_THICKNESS), HEAD_HEIGHT)
split_tool = s3d.at(s3d.box("split_cut", SPLIT_GAP_WIDTH, 2 * BASE_RADIUS, HEAD_HEIGHT), y=BASE_RADIUS, z=HEAD_HEIGHT / 2, rx=SPLIT_ANGLE_DEG)
s3d.cut(head, split_tool)
port_tool = s3d.at(s3d.cylinder("port_cut", PORT_DIAMETER, PORT_DEPTH), x=-PORT_DEPTH / 2, y=BASE_RADIUS - WALL_THICKNESS / 2, z=HEAD_HEIGHT / 2, rx=90, rz=90)
s3d.cut(head, port_tool)
s3d.chamfer(head, CHAMFER_SIZE, angle=30)
