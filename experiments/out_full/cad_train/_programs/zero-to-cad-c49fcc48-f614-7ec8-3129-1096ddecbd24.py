import sand3d as s3d
import math
PLATE_LENGTH = 80.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 5.0
CORNER_RADIUS = 5.0
LIP_THICKNESS = 6.0
LIP_HEIGHT = 4.0
LIP_CHAMFER_ANGLE = 30.0
MOUNT_HOLE_DIAMETER = 4.0
MOUNT_HOLE_OFFSET = 10.0
RIB_WIDTH = 8.0
RIB_HEIGHT = 3.0
CENTRAL_CUTOUT_RADIUS = 12.0
CHAMFER_DISTANCE = LIP_HEIGHT * math.tan(math.radians(LIP_CHAMFER_ANGLE))
BOOLEAN_CLEARANCE = PLATE_THICKNESS + LIP_HEIGHT + RIB_HEIGHT
base_profile = s3d.poly([(-PLATE_LENGTH/2, -PLATE_WIDTH/2), (PLATE_LENGTH/2, -PLATE_WIDTH/2), (PLATE_LENGTH/2, PLATE_WIDTH/2-CORNER_RADIUS), s3d.arc(center=(PLATE_LENGTH/2, PLATE_WIDTH/2), r=CORNER_RADIUS, start=-90, end=180), (-PLATE_LENGTH/2, PLATE_WIDTH/2)])
base = s3d.extrude("base", base_profile, PLATE_THICKNESS)
lip_length = PLATE_LENGTH + 2 * LIP_THICKNESS
lip_width = PLATE_WIDTH + 2 * LIP_THICKNESS
lip_profile = s3d.poly([(-lip_length/2+CHAMFER_DISTANCE, -lip_width/2), (lip_length/2-CHAMFER_DISTANCE, -lip_width/2), (lip_length/2, -lip_width/2+CHAMFER_DISTANCE), (lip_length/2, lip_width/2-CHAMFER_DISTANCE), (lip_length/2-CHAMFER_DISTANCE, lip_width/2), (-lip_length/2+CHAMFER_DISTANCE, lip_width/2), (-lip_length/2, lip_width/2-CHAMFER_DISTANCE), (-lip_length/2, -lip_width/2+CHAMFER_DISTANCE)])
lip = s3d.at(s3d.extrude("lip", lip_profile, LIP_HEIGHT), z=PLATE_THICKNESS)
s3d.join(base, lip)
s3d.hole(base, MOUNT_HOLE_DIAMETER, on=s3d.grid(2, 2, PLATE_LENGTH-2*MOUNT_HOLE_OFFSET, PLATE_WIDTH-2*MOUNT_HOLE_OFFSET))
rib_x = s3d.at(s3d.box("rib_x", RIB_WIDTH, PLATE_LENGTH, RIB_HEIGHT), z=PLATE_THICKNESS)
rib_y = s3d.at(s3d.box("rib_y", PLATE_WIDTH, RIB_WIDTH, RIB_HEIGHT), z=PLATE_THICKNESS)
s3d.join(base, rib_x, rib_y)
s3d.hole(base, 2*CENTRAL_CUTOUT_RADIUS, depth=PLATE_THICKNESS+LIP_HEIGHT+RIB_HEIGHT+BOOLEAN_CLEARANCE, on=s3d.Frame((0,0,PLATE_THICKNESS+LIP_HEIGHT+RIB_HEIGHT)))