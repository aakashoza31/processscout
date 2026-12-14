import sand3d as s3d
import math

BOTTOM_RADIUS = 40.0
TOP_RADIUS = 45.0
PLATE_THICKNESS = 5.0
VENT_RADIUS = 20.0
VENT_SLOT_LENGTH = 30.0
VENT_SLOT_WIDTH = 5.0
VENT_SLOT_COUNT = 6
PERIPHERAL_HOLE_DIAMETER = 8.0
PERIPHERAL_HOLE_DISTANCE = 35.0
CHAMFER_DISTANCE = 0.5

plate = s3d.extrude("Plate", s3d.circle(BOTTOM_RADIUS * 2), PLATE_THICKNESS, taper=-math.degrees(math.atan((TOP_RADIUS - BOTTOM_RADIUS) / PLATE_THICKNESS)))
slot_tool = s3d.extrude("Vent slot cutter", s3d.rect(VENT_SLOT_LENGTH, VENT_SLOT_WIDTH), 3 * PLATE_THICKNESS)
slot_tool = s3d.at(slot_tool, z=-PLATE_THICKNESS)
# Slot centres are the source's parallel, equally spaced placements on a 20 mm arc from 0 to 72 degrees, rounded to 0.01 mm.
slot_frames = [s3d.Frame((20.00, 0.00, 0)), s3d.Frame((19.38, 4.95, 0)), s3d.Frame((17.55, 9.08, 0)), s3d.Frame((14.61, 13.83, 0)), s3d.Frame((10.78, 16.85, 0)), s3d.Frame((6.18, 19.02, 0))]
slot_tools = s3d.at(slot_tool, on=slot_frames)
s3d.cut(plate, slot_tools)
s3d.hole(plate, PERIPHERAL_HOLE_DIAMETER, on=[s3d.Frame((PERIPHERAL_HOLE_DISTANCE, 0, 0)), s3d.Frame((-PERIPHERAL_HOLE_DISTANCE, 0, 0)), s3d.Frame((0, PERIPHERAL_HOLE_DISTANCE, 0)), s3d.Frame((0, -PERIPHERAL_HOLE_DISTANCE, 0))])
s3d.chamfer(plate, CHAMFER_DISTANCE, angle=30)
