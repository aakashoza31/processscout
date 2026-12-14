import sand3d as s3d
import math

PLATE_LENGTH = 80.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 5.0
RIB_WIDTH = 20.0
RIB_THICKNESS = 4.0
RIB_HEIGHT = 30.0
SIDE_RIB_WIDTH = 6.0
SIDE_RIB_THICKNESS = 3.0
SIDE_RIB_HEIGHT = 25.0
SIDE_RIB_GAP = 2.0
FILLET_RADIUS = 1.5
HOLE_DIAMETER = 6.0
HOLE_OFFSET_X = 30.0
HOLE_OFFSET_Y = 20.0
WELD_BEAD_RADIUS = 2.0
WELD_BEAD_HEIGHT = 2.0

plate = s3d.extrude("plate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH, r=FILLET_RADIUS), PLATE_THICKNESS)
plate = s3d.at(plate, z=0)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(2, 2, 2 * HOLE_OFFSET_X, 2 * HOLE_OFFSET_Y))
side_rib_pos = RIB_WIDTH / 2 + SIDE_RIB_GAP + SIDE_RIB_WIDTH / 2
boolean_overlap = PLATE_THICKNESS * 0.001
rib_bottom = PLATE_THICKNESS - boolean_overlap
main_rib = s3d.at(s3d.box("main rib", RIB_WIDTH, RIB_THICKNESS, RIB_HEIGHT + boolean_overlap), z=rib_bottom)
left_rib = s3d.at(s3d.box("left rib", SIDE_RIB_WIDTH, SIDE_RIB_THICKNESS, SIDE_RIB_HEIGHT + boolean_overlap), x=-side_rib_pos, z=rib_bottom)
right_rib = s3d.at(s3d.box("right rib", SIDE_RIB_WIDTH, SIDE_RIB_THICKNESS, SIDE_RIB_HEIGHT + boolean_overlap), x=side_rib_pos, z=rib_bottom)
s3d.join(plate, main_rib, left_rib, right_rib)