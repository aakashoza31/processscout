import sand3d as s3d

TUBE_LENGTH = 80
OUTER_RADIUS = 20
WALL_THICKNESS = 2
SLOT_WIDTH = 5
FILLET_RADIUS = 0.5

tube = s3d.cylinder("tube", OUTER_RADIUS * 2, TUBE_LENGTH)
inner = s3d.at(s3d.cylinder("inner cavity", (OUTER_RADIUS - WALL_THICKNESS) * 2, TUBE_LENGTH - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(tube, inner)
slot = s3d.at(s3d.box("slot", SLOT_WIDTH, OUTER_RADIUS * 2, TUBE_LENGTH * 2), x=OUTER_RADIUS - SLOT_WIDTH / 2, z=-TUBE_LENGTH * 1.5)
s3d.cut(tube, slot)