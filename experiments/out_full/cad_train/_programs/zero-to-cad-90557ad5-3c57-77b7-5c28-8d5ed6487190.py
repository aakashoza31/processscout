import sand3d as s3d
import math

BASE_LENGTH = 80.0
BASE_WIDTH = 50.0
BASE_HEIGHT = 20.0
CHAMFER_DISTANCE = 1.0
DRAFT_ANGLE = 2.0
VENT_RADIUS = 5.0
VENT_OFFSET_X = 20.0
THROUGH_HOLE_DIAMETER = 10.0
RIB_THICKNESS = 4.0
RIB_HEIGHT = BASE_HEIGHT * 0.8
RIB_OFFSET = 5.0

extrusion_height = BASE_HEIGHT - CHAMFER_DISTANCE
base = s3d.extrude("EjectorStopBlock", s3d.rect(BASE_LENGTH, BASE_WIDTH), extrusion_height, taper=DRAFT_ANGLE)
rib_length_y = BASE_WIDTH - 2 * RIB_OFFSET
rib_x = -BASE_LENGTH / 2 + RIB_OFFSET + RIB_THICKNESS / 2
rib2_x = rib_x + BASE_LENGTH - 2 * RIB_OFFSET - RIB_THICKNESS
rib1 = s3d.at(s3d.box("Rib1", RIB_THICKNESS, rib_length_y, RIB_HEIGHT), x=rib_x)
rib2 = s3d.at(s3d.box("Rib2", RIB_THICKNESS, rib_length_y, RIB_HEIGHT), x=rib2_x)
s3d.join(base, rib1, rib2)
s3d.hole(base, THROUGH_HOLE_DIAMETER, csk=(THROUGH_HOLE_DIAMETER + 2 * CHAMFER_DISTANCE, 90))
s3d.hole(base, 2 * VENT_RADIUS, on=s3d.Frame((VENT_OFFSET_X, BASE_WIDTH / 2, extrusion_height / 2), normal=(0, -1, 0)))