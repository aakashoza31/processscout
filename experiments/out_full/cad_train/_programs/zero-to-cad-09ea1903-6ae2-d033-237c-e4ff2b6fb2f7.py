import sand3d as s3d
import math

RAIL_LENGTH = 80.0
RAIL_WIDTH = 30.0
RAIL_THICKNESS = 10.0
RIB_WIDTH = 12.0
RIB_HEIGHT = 6.0
FILLET_RADIUS = 2.0
CHAMFER_DISTANCE = 0.5
SCREW_HOLE_DIAMETER = 3.0
SCREW_HOLE_SPACING = 15.0
END_MARGIN = 5.0

rail = s3d.extrude("Rail", s3d.poly([(-RAIL_WIDTH / 2, -RAIL_THICKNESS / 2), (RAIL_WIDTH / 2, -RAIL_THICKNESS / 2), (RAIL_WIDTH / 2, RAIL_THICKNESS / 2), (RIB_WIDTH / 2, RAIL_THICKNESS / 2), (RIB_WIDTH / 2, RAIL_THICKNESS / 2 + RIB_HEIGHT), (-RIB_WIDTH / 2, RAIL_THICKNESS / 2 + RIB_HEIGHT), (-RIB_WIDTH / 2, RAIL_THICKNESS / 2), (-RAIL_WIDTH / 2, RAIL_THICKNESS / 2)]), RAIL_LENGTH)
s3d.fillet(rail, FILLET_RADIUS, edges="side")
s3d.chamfer(rail, CHAMFER_DISTANCE, angle=30)
hole_count_along = int((RAIL_LENGTH - 2 * END_MARGIN) / SCREW_HOLE_SPACING) + 1
hole_frames = s3d.grid(1, hole_count_along, 0, SCREW_HOLE_SPACING, on=s3d.Frame((0, 0, END_MARGIN), normal=(1, 0, 0), up=(0, 0, 1)))
s3d.hole(rail, SCREW_HOLE_DIAMETER, on=hole_frames)
