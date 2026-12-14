import sand3d as s3d
KNOB_OUTER_DIA = 60
KNOB_HEIGHT = 12
WALL_THICKNESS = 1.0
SLOT_WIDTH = 8
SLOT_HEIGHT = 30
SLOT_DEPTH = 4
outer = s3d.cylinder("Knob", KNOB_OUTER_DIA, KNOB_HEIGHT)
# Hollow from the top, retaining the 1 mm bottom and radial wall.
s3d.pocket(outer, s3d.circle(KNOB_OUTER_DIA - 2 * WALL_THICKNESS), depth=KNOB_HEIGHT - WALL_THICKNESS, on=outer.face("top"))
# The workplane is tangent to +X; local X points along global Y and local Y is Z.
slot = s3d.box("Cable slot cutter", SLOT_WIDTH, SLOT_HEIGHT, SLOT_DEPTH + WALL_THICKNESS)
slot = s3d.at(slot, x=KNOB_OUTER_DIA / 2 - SLOT_DEPTH / 2, z=KNOB_HEIGHT / 2, ry=90)
s3d.cut(outer, slot)