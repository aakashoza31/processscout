import sand3d as s3d

BODY_HEIGHT = 80.0
OUTER_DIAMETER = 70.0
WALL_THICKNESS = 5.0
FLANGE_HEIGHT = 10.0
PORT_DIAMETER = 12.0
PORT_Z = 40.0
PORT_LENGTH = WALL_THICKNESS + 10.0
SENSOR_WIDTH = 20.0
SENSOR_HEIGHT = 10.0
SENSOR_DEPTH = 8.0
SENSOR_OFFSET_Z = 55.0
CHAMFER_DISTANCE = 2.0

body = s3d.revolve("ValveBody", [(35.0, 0.0), (35.0, 70.0), (40.0, 70.0), (40.0, 80.0), (30.0, 80.0), (30.0, 0.0)])
port = s3d.cylinder("port_tool", PORT_DIAMETER, PORT_LENGTH)
port_frames = [s3d.Frame((0, 32.5, PORT_Z), normal=(1, 0, 0)), s3d.Frame((0, -32.5, PORT_Z), normal=(1, 0, 0))]
ports = s3d.at(port, on=port_frames)
s3d.cut(body, ports)
sensor = s3d.box("sensor_tool", SENSOR_DEPTH, SENSOR_WIDTH, SENSOR_HEIGHT)
sensor = s3d.at(sensor, x=-4.0, y=31.0, z=SENSOR_OFFSET_Z)
s3d.cut(body, sensor)
s3d.chamfer(body, CHAMFER_DISTANCE, angle=11.459)
