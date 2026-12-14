import sand3d as s3d

PLATE_LENGTH = 80
PLATE_WIDTH = 60
PLATE_THICKNESS = 8
OVAL_WIDTH = 30
OVAL_HEIGHT = 20
RIB_WIDTH = 6
RIB_ROOT_FILLET = 1.0
OUTER_CHAMFER = 0.5
RIB_CLEARANCE = 5

rib_start = OVAL_WIDTH / 2 + RIB_CLEARANCE
rib_length = PLATE_LENGTH / 2 - rib_start - RIB_CLEARANCE
rib_center_offset = rib_start + rib_length / 2

plate = s3d.box("Plate", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS)
ellipse_tool = s3d.at(s3d.extrude("Oval cutter", s3d.ellipse(2 * OVAL_WIDTH, 2 * OVAL_HEIGHT), PLATE_THICKNESS + 2 * OUTER_CHAMFER, both=True), z=PLATE_THICKNESS / 2)
s3d.cut(plate, ellipse_tool)

def rounded_rib(x, y, angle):
    rib = s3d.extrude("Rib", s3d.rect(RIB_WIDTH, rib_length, r=RIB_ROOT_FILLET), PLATE_THICKNESS)
    return s3d.at(rib, x=x, y=y, rz=angle)

ribs = [rounded_rib(rib_center_offset, 0, 0), rounded_rib(0, rib_center_offset, 90), rounded_rib(-rib_center_offset, 0, 180), rounded_rib(0, -rib_center_offset, 270)]
s3d.join(plate, ribs)
s3d.chamfer(plate, OUTER_CHAMFER, edges="top")