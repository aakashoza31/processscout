import sand3d as s3d
import math

BODY_LENGTH = 100.0
MAX_OUTER_RADIUS = 30.0
MIN_OUTER_RADIUS = 15.0
MAX_INNER_RADIUS = 10.0
MIN_INNER_RADIUS = 5.0
STEP_HEIGHT = 5.0
CHAMFER_SIZE = 1.0
PORT_DIAMETER = 4.0
PORT_SPACING = 15.0
PORT_ROWS = 2

body = s3d.extrude("Hollow tapered body", s3d.circle(2 * MAX_OUTER_RADIUS), BODY_LENGTH, taper=math.degrees(math.atan((MAX_OUTER_RADIUS - MIN_OUTER_RADIUS) / BODY_LENGTH)))
channel = s3d.extrude("Inner channel cutter", s3d.circle(2 * (MAX_INNER_RADIUS + (MAX_INNER_RADIUS - MIN_INNER_RADIUS) * STEP_HEIGHT / BODY_LENGTH)), BODY_LENGTH + 2 * STEP_HEIGHT, taper=math.degrees(math.atan((MAX_INNER_RADIUS - MIN_INNER_RADIUS) / BODY_LENGTH)))
channel = s3d.at(channel, z=-STEP_HEIGHT)
s3d.cut(body, channel)
port_tool = s3d.cylinder("Side port", PORT_DIAMETER, 2 * MAX_OUTER_RADIUS + STEP_HEIGHT)
port_frames = s3d.grid(7, PORT_ROWS, PORT_SPACING, STEP_HEIGHT, on=s3d.Frame((22.5, 0, BODY_LENGTH / 2), normal=(1, 0, 0), up=(0, 0, 1)))
s3d.cut(body, s3d.at(port_tool, on=port_frames))
s3d.chamfer(body, CHAMFER_SIZE, angle=30)
