import sand3d as s3d

HALF_OUTER_X = 482.6
OUTER_SIDE_Y = 393.7
HALF_CHAMFER_X = 390.525
OUTER_END_Y = 501.65
PLATE_THICKNESS = 6.35
RAIL_HEIGHT_NEAR = 50.8
RAIL_HEIGHT_FAR = 12.7
RAIL_HALF_LENGTH = 406.4
RAIL_WIDTH = 38.1
FAR_RAIL_Y0 = 101.6
FAR_RAIL_Y1 = 139.7

plate = s3d.extrude("Plate", s3d.poly([
    (HALF_OUTER_X, OUTER_SIDE_Y),
    (HALF_OUTER_X, -OUTER_SIDE_Y),
    (HALF_CHAMFER_X, -OUTER_END_Y),
    (-HALF_CHAMFER_X, -OUTER_END_Y),
    (-HALF_OUTER_X, -OUTER_SIDE_Y),
    (-HALF_OUTER_X, OUTER_SIDE_Y),
    (-HALF_CHAMFER_X, OUTER_END_Y),
    (HALF_CHAMFER_X, OUTER_END_Y),
]), PLATE_THICKNESS)
near_rail = s3d.extrude("NearRail", s3d.rect(2 * RAIL_HALF_LENGTH, RAIL_WIDTH), RAIL_HEIGHT_NEAR)
near_rail = s3d.at(near_rail, y=-OUTER_SIDE_Y + RAIL_WIDTH / 2)
far_rail = s3d.extrude("FarRail", s3d.rect(2 * RAIL_HALF_LENGTH, FAR_RAIL_Y1 - FAR_RAIL_Y0), RAIL_HEIGHT_FAR)
far_rail = s3d.at(far_rail, y=(FAR_RAIL_Y0 + FAR_RAIL_Y1) / 2)
s3d.join(plate, near_rail, far_rail)