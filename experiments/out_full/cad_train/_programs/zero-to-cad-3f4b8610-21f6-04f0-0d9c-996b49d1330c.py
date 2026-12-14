import sand3d as s3d
import math

LENGTH = 80.0
WIDTH = 40.0
THICKNESS = 8.0
CAVITY_WIDTH = 20.0
CAVITY_DEPTH = 30.0
INNER_ROUND_RADIUS = 5.0
SIDE_GAP_WIDTH = 10.0
SIDE_GAP_HEIGHT = 35.0
RIB_WIDTH = 6.0
RIB_HEIGHT = 15.0
RIB_OFFSET = 12.0
RIB_THICKNESS = 4.0
HOLE_DIAMETER = 6.0
COUNTERBORE_DIAMETER = 10.0
COUNTERBORE_DEPTH = 4.0
HOLE_OFFSET = 20.0
FILLET_RADIUS_INNER = 2.0
CHAMFER_DISTANCE = 1.0

body = s3d.box("Body", LENGTH, WIDTH, THICKNESS)
cut_depth = THICKNESS + RIB_THICKNESS + 2.0
cavity = s3d.at(s3d.box("Cavity", CAVITY_WIDTH, CAVITY_DEPTH, cut_depth), z=-1.0)
gap = s3d.at(s3d.box("Side gap", SIDE_GAP_WIDTH, SIDE_GAP_HEIGHT, cut_depth), z=-1.0)
round_opening = s3d.at(s3d.cylinder("Round opening", INNER_ROUND_RADIUS * 2, cut_depth), z=-1.0)
s3d.cut(body, cavity, gap, round_opening)
rib = s3d.at(s3d.box("Rib", RIB_WIDTH, RIB_HEIGHT, RIB_THICKNESS), x=RIB_OFFSET, y=(WIDTH - RIB_WIDTH) / 2, z=THICKNESS)
s3d.join(body, rib)
hole_frame = s3d.Frame((HOLE_OFFSET, WIDTH / 2, THICKNESS))
s3d.hole(body, HOLE_DIAMETER, on=hole_frame, cbore=(COUNTERBORE_DIAMETER, COUNTERBORE_DEPTH))
s3d.chamfer(body, CHAMFER_DISTANCE, edges="top bottom")