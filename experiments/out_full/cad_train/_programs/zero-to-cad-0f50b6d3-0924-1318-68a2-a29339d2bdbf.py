import sand3d as s3d
import math
PEDESTAL_HEIGHT = 30.0
HEX_FLAT_TO_FLAT = 60.0
CORNER_CHAMFER = 2.0
BORE_DIAMETER = 10.0
ARC_OFFSET = 5.0
HEX_RADIUS = HEX_FLAT_TO_FLAT / (2 * math.cos(math.radians(30)))
ARC_CENTER_RADIUS = ARC_OFFSET * 2
ARC_RADIUS = math.sqrt((HEX_RADIUS * math.cos(math.radians(30)) - ARC_CENTER_RADIUS) ** 2 + (HEX_RADIUS * 0.5) ** 2)
ARC_CENTER = (ARC_CENTER_RADIUS * math.cos(math.radians(60)), ARC_CENTER_RADIUS * math.sin(math.radians(60)))
ARC_START = math.degrees(math.atan2(HEX_RADIUS * 0.5 - ARC_CENTER[1], HEX_RADIUS * math.cos(math.radians(30)) - ARC_CENTER[0]))
ARC_END = math.degrees(math.atan2(HEX_RADIUS - ARC_CENTER[1], -ARC_CENTER[0]))
Y_CENTER = 0.2233
pedestal = s3d.extrude("Pedestal", s3d.poly([
    (HEX_RADIUS * math.cos(math.radians(-30)), HEX_RADIUS * math.sin(math.radians(-30)) - Y_CENTER),
    (HEX_RADIUS * math.cos(math.radians(30)), HEX_RADIUS * math.sin(math.radians(30)) - Y_CENTER),
    s3d.arc(center=(ARC_CENTER[0], ARC_CENTER[1] - Y_CENTER), r=ARC_RADIUS, start=ARC_START, end=ARC_END),
    (HEX_RADIUS * math.cos(math.radians(150)), HEX_RADIUS * math.sin(math.radians(150)) - Y_CENTER),
    (HEX_RADIUS * math.cos(math.radians(210)), HEX_RADIUS * math.sin(math.radians(210)) - Y_CENTER),
    (HEX_RADIUS * math.cos(math.radians(270)), HEX_RADIUS * math.sin(math.radians(270)) - Y_CENTER),
]), PEDESTAL_HEIGHT)
s3d.chamfer(pedestal, CORNER_CHAMFER, edges="top")
s3d.hole(pedestal, BORE_DIAMETER)