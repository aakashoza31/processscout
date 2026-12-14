import sand3d as s3d
import math
OUTER_SQUARE_SIDE = 60
INNER_SQUARE_SIDE = 40
BRACKET_HEIGHT = 30
RIB_THICKNESS = 4
RIB_OVERLAP = 1
CHAMFER_DISTANCE = 2
HOLE_DIAMETER = 6
HOLE_SPACING = 30
side_run = (OUTER_SQUARE_SIDE - INNER_SQUARE_SIDE) / 2
bracket = s3d.extrude("Bracket", s3d.rect(OUTER_SQUARE_SIDE, OUTER_SQUARE_SIDE), BRACKET_HEIGHT, taper=math.degrees(math.atan(side_run / BRACKET_HEIGHT)))
s3d.chamfer(bracket, CHAMFER_DISTANCE, edges="top bottom")
rib_center_x = OUTER_SQUARE_SIDE / 2 + RIB_THICKNESS / 2 - RIB_OVERLAP
rib = s3d.at(s3d.box("Rib", RIB_THICKNESS, OUTER_SQUARE_SIDE, BRACKET_HEIGHT), x=rib_center_x)
s3d.join(bracket, rib)
s3d.hole(bracket, HOLE_DIAMETER, on=s3d.grid(2, 1, HOLE_SPACING))