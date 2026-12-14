import sand3d as s3d
OUTER_RADIUS = 14.0
POCKET_RADIUS = 13.0
BORE_RADIUS = 3.25
BASE_THICKNESS = 2.0
RIM_HEIGHT = 5.0
ARM_INNER_X = 5.5
ARM_OUTER_X = 17.5
ARM_WIDTH = 2.0
ARM_BOTTOM = 2.0
ARM_TOP = 4.0
RAIL_WIDTH = 1.0
RAIL_INNER_X = 16.5
RAIL_OUTER_X = 17.5
RAIL_BOTTOM = 2.0
RAIL_TOP = 7.0
RAIL_DEPTH = 0.5

part = s3d.cylinder("cup", 2 * OUTER_RADIUS, BASE_THICKNESS + RIM_HEIGHT)
part = s3d.at(part, x=-((ARM_OUTER_X - OUTER_RADIUS) / 2))
pocket = s3d.cylinder("interior pocket", 2 * POCKET_RADIUS, RIM_HEIGHT)
pocket = s3d.at(pocket, x=-((ARM_OUTER_X - OUTER_RADIUS) / 2), z=BASE_THICKNESS)
part = s3d.cut(part, pocket)
s3d.hole(part, 2 * BORE_RADIUS)
arm = s3d.box("radial arm", ARM_OUTER_X - ARM_INNER_X, ARM_WIDTH, ARM_TOP - ARM_BOTTOM)
arm = s3d.at(arm, x=(ARM_INNER_X + ARM_OUTER_X) / 2 - (ARM_OUTER_X - OUTER_RADIUS) / 2, z=ARM_BOTTOM)
part = s3d.join(part, arm)
rail_height = RAIL_TOP - RAIL_BOTTOM
rail = s3d.box("end rail", RAIL_OUTER_X - RAIL_INNER_X, RAIL_DEPTH, rail_height)
rail = s3d.at(rail, x=(RAIL_INNER_X + RAIL_OUTER_X) / 2 - (ARM_OUTER_X - OUTER_RADIUS) / 2, y=ARM_WIDTH / 2 - RAIL_DEPTH / 2, z=RAIL_BOTTOM)
other_rail = s3d.copy(rail)
other_rail = s3d.at(other_rail, y=-(ARM_WIDTH / 2 - RAIL_DEPTH / 2))
lip = s3d.box("end lip", RAIL_DEPTH, ARM_WIDTH, rail_height)
lip = s3d.at(lip, x=RAIL_OUTER_X - RAIL_DEPTH / 2 - (ARM_OUTER_X - OUTER_RADIUS) / 2, z=RAIL_BOTTOM)
part = s3d.join(part, rail, other_rail, lip)