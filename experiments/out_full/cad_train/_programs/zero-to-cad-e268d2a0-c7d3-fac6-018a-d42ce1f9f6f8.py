import sand3d as s3d

OUTER_RADIUS_SMALL = 20
OUTER_RADIUS_LARGE = 30
OFFSET_DISTANCE = 10
HOUSING_LENGTH = 50
BORE_RADIUS = 10
WALL_THICKNESS = 5
FILLET_RADIUS = 2
MOUNT_HOLE_RADIUS = 3
SLOT_WIDTH = 8
SLOT_DEPTH = 10

housing = s3d.loft("Housing",
    s3d.at(s3d.circle(2 * OUTER_RADIUS_SMALL), x=-OFFSET_DISTANCE, z=0),
    s3d.at(s3d.circle(2 * OUTER_RADIUS_LARGE), x=0, z=HOUSING_LENGTH))
s3d.hole(housing, 2 * BORE_RADIUS, on=(-OFFSET_DISTANCE + OFFSET_DISTANCE, 0))
s3d.soften(housing, FILLET_RADIUS, angle=12)
s3d.hole(housing, 2 * MOUNT_HOLE_RADIUS,
          on=s3d.ring(4, OUTER_RADIUS_LARGE - 5).move(x=0))
slot_inner_y = OUTER_RADIUS_SMALL - WALL_THICKNESS
slot_outer_y = OUTER_RADIUS_LARGE + OFFSET_DISTANCE + WALL_THICKNESS
slot = s3d.at(s3d.box("SideSlot", SLOT_WIDTH, slot_outer_y - slot_inner_y, SLOT_DEPTH),
              x=-OFFSET_DISTANCE / 2, y=(slot_outer_y + slot_inner_y) / 2,
              z=HOUSING_LENGTH / 2 - SLOT_DEPTH / 2)
s3d.cut(housing, slot)