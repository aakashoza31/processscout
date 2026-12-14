import sand3d as s3d

JAW_TOTAL_WIDTH = 80.0
JAW_TOTAL_HEIGHT = 40.0
ARM_THICKNESS = 10.0
BASE_THICKNESS = 12.0
MATERIAL_THICKNESS = 8.0
HOLE_DIAMETER = 12.0
FILLET_RADIUS = 2.0
CHAMFER_DISTANCE = 1.0
MOUNT_HOLE_DIAMETER = 5.0
MOUNT_HOLE_OFFSET_Y = 20.0
RIB_HEIGHT = 4.0
RIB_THICKNESS = 2.0
RIB_SPACING = 20.0

outer_half_width = JAW_TOTAL_WIDTH / 2
outer_half_height = (BASE_THICKNESS + JAW_TOTAL_HEIGHT) / 2
slot_half_width = (JAW_TOTAL_WIDTH - 2 * ARM_THICKNESS) / 2
slot_bottom = BASE_THICKNESS
slot_top = BASE_THICKNESS + JAW_TOTAL_HEIGHT
center_y = (slot_top - outer_half_height) / 2
outline = [(-outer_half_width, -outer_half_height-center_y), (outer_half_width, -outer_half_height-center_y), (outer_half_width, slot_top-center_y), (slot_half_width, slot_top-center_y), (slot_half_width, slot_bottom-center_y), (-slot_half_width, slot_bottom-center_y), (-slot_half_width, slot_top-center_y), (-outer_half_width, slot_top-center_y)]
jaw = s3d.extrude("Jaw", s3d.poly(outline), MATERIAL_THICKNESS)
s3d.fillet(jaw, FILLET_RADIUS, edges="side")
s3d.hole(jaw, HOLE_DIAMETER, on=(0, -center_y))
s3d.hole(jaw, MOUNT_HOLE_DIAMETER, on=s3d.grid(2, 1, JAW_TOTAL_WIDTH-ARM_THICKNESS).move(y=BASE_THICKNESS+JAW_TOTAL_HEIGHT/2-center_y))
s3d.chamfer(jaw, CHAMFER_DISTANCE, edges="top")