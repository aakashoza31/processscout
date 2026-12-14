import sand3d as s3d

OUTER_DIAMETER = 80
CAP_HEIGHT = 20
WALL_THICKNESS = 5
GROOVE_WIDTH = 3
GROOVE_DEPTH = 2
FILLET_RADIUS = 2
MOUNTING_HOLE_DIA = 4
MOUNTING_HOLE_OFFSET = 10
KEY_SLOT_WIDTH = 6
KEY_SLOT_HEIGHT = 10
SLOT_DEPTH = WALL_THICKNESS / 2

outer_radius = OUTER_DIAMETER / 2
inner_radius = outer_radius - WALL_THICKNESS
mounting_hole_radius = outer_radius - MOUNTING_HOLE_OFFSET
key_slot_center_y = -(outer_radius - WALL_THICKNESS - KEY_SLOT_WIDTH / 2)

cap = s3d.cylinder("Cap", OUTER_DIAMETER, CAP_HEIGHT)
cavity = s3d.cylinder("Interior cavity", inner_radius * 2, CAP_HEIGHT - WALL_THICKNESS)
s3d.at(cavity, z=0)
s3d.cut(cap, cavity)
s3d.pocket(cap, s3d.circle((inner_radius - GROOVE_WIDTH) * 2), depth=GROOVE_DEPTH, on=cap.face("top"))
s3d.hole(cap, MOUNTING_HOLE_DIA, on=s3d.ring(4, mounting_hole_radius))
slot_tool = s3d.box("Key slot", KEY_SLOT_WIDTH, KEY_SLOT_HEIGHT, SLOT_DEPTH)
s3d.at(slot_tool, x=0, y=key_slot_center_y, z=CAP_HEIGHT - SLOT_DEPTH)
s3d.cut(cap, slot_tool)
s3d.chamfer(cap, FILLET_RADIUS, angle=30)