import sand3d as s3d

VALVE_WIDTH = 60.0
VALVE_HEIGHT = 40.0
BODY_THICKNESS = 20.0
WALL_THICKNESS = 5.0
PORT_DIA = 12.0
CHAMFER_SIZE = 1.0
SEAM_GAP = 0.8
SEAM_DEPTH = BODY_THICKNESS * 0.5

valve = s3d.box("Valve", VALVE_WIDTH, VALVE_HEIGHT, BODY_THICKNESS)
s3d.chamfer(valve, CHAMFER_SIZE, edges="top")
port_tool = s3d.at(s3d.cylinder("Port tool", PORT_DIA, VALVE_WIDTH + PORT_DIA), ry=90, z=BODY_THICKNESS / 2)
s3d.cut(valve, port_tool)
seam_tool = s3d.at(s3d.box("Seam tool", SEAM_DEPTH, SEAM_GAP, VALVE_HEIGHT + CHAMFER_SIZE), x=SEAM_DEPTH / 2, z=BODY_THICKNESS / 2)
s3d.cut(valve, seam_tool)