import sand3d as s3d

OVERALL_WIDTH = 80.0
OVERALL_HEIGHT = 60.0
OVERALL_DEPTH = 20.0
WALL_THICKNESS = 2.0
HINGE_SLOT_WIDTH = 6.0
HINGE_SLOT_DEPTH = 3.0
SNAP_FIT_RADIUS = 4.0
SNAP_FIT_SPACING = 30.0
RIB_WIDTH = 4.0
RIB_HEIGHT = 8.0
RIB_SPACING = 12.0
CHAMFER_DISTANCE = 0.5

outer_profile = s3d.poly([
    (-OVERALL_WIDTH / 2, -OVERALL_HEIGHT / 2),
    (OVERALL_WIDTH / 2, -OVERALL_HEIGHT / 2),
    (OVERALL_WIDTH / 2, OVERALL_HEIGHT / 2 - HINGE_SLOT_DEPTH),
    (OVERALL_WIDTH / 2 - HINGE_SLOT_WIDTH, OVERALL_HEIGHT / 2 - HINGE_SLOT_DEPTH),
    (OVERALL_WIDTH / 2 - HINGE_SLOT_WIDTH, OVERALL_HEIGHT / 2),
    (-OVERALL_WIDTH / 2, OVERALL_HEIGHT / 2),
])
inner_width = OVERALL_WIDTH - 2 * WALL_THICKNESS
inner_height = OVERALL_HEIGHT - 2 * WALL_THICKNESS
inner_hinge_x = OVERALL_WIDTH / 2 - HINGE_SLOT_WIDTH - WALL_THICKNESS
inner_hinge_y = OVERALL_HEIGHT / 2 - WALL_THICKNESS
inner_step_y = OVERALL_HEIGHT / 2 - HINGE_SLOT_DEPTH - WALL_THICKNESS
inner_profile = s3d.poly([
    (-inner_width / 2, -inner_height / 2),
    (inner_width / 2, -inner_height / 2),
    (inner_width / 2, inner_step_y),
    (inner_hinge_x, inner_step_y),
    (inner_hinge_x, inner_hinge_y),
    (-inner_width / 2, inner_hinge_y),
])
cover = s3d.extrude("ClamshellCover", outer_profile, OVERALL_DEPTH)
cavity = s3d.at(s3d.extrude("InnerCavity", inner_profile, OVERALL_DEPTH), z=WALL_THICKNESS)
s3d.cut(cover, cavity)
s3d.chamfer(cover, CHAMFER_DISTANCE, angle=45)