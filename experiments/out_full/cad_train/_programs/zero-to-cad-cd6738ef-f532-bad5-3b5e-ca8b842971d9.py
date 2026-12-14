import sand3d as s3d
import math

WIDTH = 60.0
DEPTH = 40.0
HEIGHT = 80.0
TOP_WIDTH = 45.0
RIB_THICKNESS = 5.0
RIB_SPACING = 12.0
RIB_HEIGHT = 30.0
RIB_MARGIN = 4.0
VENT_WIDTH = 8.0
VENT_HEIGHT = 30.0
VENT_OFFSET = 10.0
CHAMFER = 1.0

body = s3d.loft("body", s3d.at(s3d.rect(WIDTH, DEPTH), z=0), s3d.at(s3d.rect(TOP_WIDTH, DEPTH), z=HEIGHT))
rib_tool = s3d.box("rib groove cutter", RIB_THICKNESS, DEPTH - 2 * RIB_MARGIN, RIB_HEIGHT + 2 * CHAMFER)
rib_tools = s3d.at(rib_tool, on=s3d.grid(5, 1, RIB_SPACING), z=HEIGHT - RIB_HEIGHT)
s3d.cut(body, rib_tools)
vent_tool = s3d.box("vent cutter", WIDTH / 2 + 2 * CHAMFER, VENT_WIDTH, VENT_HEIGHT)
vent_tool = s3d.at(vent_tool, x=TOP_WIDTH / 2 - WIDTH / 4 + CHAMFER, z=HEIGHT / 2 + VENT_OFFSET - VENT_HEIGHT / 2)
s3d.cut(body, vent_tool)
s3d.chamfer(body, CHAMFER, angle=30)
