import sand3d as s3d

GEAR_DIAMETER = 60.0
GEAR_THICKNESS = 12.0
GEAR_TEETH = 20
TOOTH_WIDTH = 4.0
TOOTH_DEPTH = 5.0
BORE_DIAMETER = 6.0
XMOUNT_WIDTH = 30.0
XMOUNT_DEPTH = 10.0
XMOUNT_HEIGHT = 8.0
CHAMFER_SIZE = 0.2
BASE_RADIUS = (GEAR_DIAMETER - 2 * TOOTH_DEPTH) / 2.0
CUTTER_EXTRA = CHAMFER_SIZE

g = s3d.cylinder("Gear", GEAR_DIAMETER, GEAR_THICKNESS)
s3d.hole(g, BORE_DIAMETER)
tool = s3d.box("tooth pocket tool", TOOTH_WIDTH, TOOTH_DEPTH, GEAR_THICKNESS + 2 * CUTTER_EXTRA)
tool = s3d.at(tool, x=BASE_RADIUS + TOOTH_DEPTH / 2.0, z=-CUTTER_EXTRA)
s3d.cut(g, s3d.at(tool, on=s3d.ring(GEAR_TEETH, 0)))
socket_y_min = -GEAR_THICKNESS / 2.0 + XMOUNT_DEPTH / 2.0
socket_y_max = socket_y_min + XMOUNT_DEPTH
half_socket_width = XMOUNT_WIDTH / 2.0
socket = s3d.poly([(-half_socket_width + CHAMFER_SIZE, socket_y_min), (half_socket_width - CHAMFER_SIZE, socket_y_min), (half_socket_width, socket_y_min + CHAMFER_SIZE), (half_socket_width, socket_y_max - CHAMFER_SIZE), (half_socket_width - CHAMFER_SIZE, socket_y_max), (-half_socket_width + CHAMFER_SIZE, socket_y_max), (-half_socket_width, socket_y_max - CHAMFER_SIZE), (-half_socket_width, socket_y_min + CHAMFER_SIZE)])
socket_tool = s3d.extrude("socket pocket tool", socket, XMOUNT_HEIGHT + CUTTER_EXTRA)
socket_tool = s3d.at(socket_tool, z=XMOUNT_HEIGHT / 2.0)
s3d.cut(g, socket_tool)