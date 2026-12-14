import sand3d as s3d

OUTER_DIAMETER = 80.0
CAP_THICKNESS = 5.0
FLANGE_WIDTH = 10.0
RIB_THICKNESS = 2.0
RIB_HEIGHT = 2.0
RIB_SPACING = 12.0
HOLE_DIAMETER = 4.0
HOLE_ROWS = 2
HOLE_COLS = 3
HOLE_PITCH = 20.0
CHAMFER_SIZE = 0.5

outer_radius = OUTER_DIAMETER / 2
inner_radius = outer_radius - CAP_THICKNESS
inner_diameter = inner_radius * 2
disk_diameter = OUTER_DIAMETER + 2 * FLANGE_WIDTH
rib_count = int(inner_diameter // RIB_SPACING) + 1

cap = s3d.cylinder("Cap", disk_diameter, CAP_THICKNESS)
rib_across_x = s3d.box("ribs across x", RIB_THICKNESS, inner_diameter, RIB_HEIGHT)
rib_across_x = s3d.at(rib_across_x, on=s3d.grid(rib_count, 1, RIB_SPACING).move(x=1))
rib_across_y = s3d.box("ribs across y", inner_diameter, RIB_THICKNESS, RIB_HEIGHT)
rib_across_y = s3d.at(rib_across_y, on=s3d.grid(rib_count, 1, RIB_SPACING).turn(rz=90).move(y=1))
s3d.join(cap, rib_across_x, rib_across_y)
s3d.hole(cap, HOLE_DIAMETER, on=s3d.grid(HOLE_COLS, HOLE_ROWS, HOLE_PITCH, HOLE_PITCH))
s3d.chamfer(cap, CHAMFER_SIZE, edges="top")