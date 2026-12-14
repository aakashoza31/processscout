import sand3d as s3d

BASE_DIAMETER = 80.0
BASE_HEIGHT = 8.0
SLOT_WIDTH = 12.0
SLOT_LENGTH = 30.0
BORDER_THICKNESS = 6.0
BORDER_HEIGHT = 4.0
HOLE_DIAMETER = 4.0
CHAMFER_SIZE = 0.8
RIB_WIDTH = 20.0
RIB_LENGTH = 40.0
RIB_HEIGHT = 3.0
FILLET_RADIUS = 1.2

base_radius = BASE_DIAMETER / 2
border_radius = base_radius + BORDER_THICKNESS
hole_offset = BASE_DIAMETER * 0.35

base = s3d.cylinder("parametric_part", BASE_DIAMETER, BASE_HEIGHT)
slot = s3d.at(s3d.box("slot_cutter", SLOT_LENGTH, SLOT_WIDTH, BASE_HEIGHT), z=0)
s3d.cut(base, slot)
upper_disk = s3d.at(s3d.cylinder("upper_disk", 2 * border_radius, BORDER_HEIGHT), z=BASE_HEIGHT)
s3d.fillet(upper_disk, FILLET_RADIUS, edges="top")
s3d.join(base, upper_disk)
rib = s3d.at(s3d.box("underside_rib", RIB_LENGTH, RIB_WIDTH, RIB_HEIGHT), z=-RIB_HEIGHT)
s3d.join(base, rib)
s3d.hole(base, HOLE_DIAMETER, on=[(0, 0), (hole_offset, 0), (-hole_offset, 0), (0, hole_offset), (0, -hole_offset)])