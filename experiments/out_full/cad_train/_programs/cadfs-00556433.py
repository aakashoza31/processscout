import sand3d as s3d
SIDE = 60.0
LENGTH = 300.0
CENTRAL_OPENING = 30.0
CORNER_HOLE_RADIUS = 3.0
INNER_HOLE_RADIUS = 2.5
SLOT_WIDTH = 3.0
SLOT_DEPTH = 8.0
CORNER_ROUND = 2.0
BEVEL_SIZE = 0.7
body = s3d.box("Extrusion", SIDE, SIDE, LENGTH)
opening = s3d.extrude("Central opening", s3d.rect(CENTRAL_OPENING, CENTRAL_OPENING, r=CORNER_ROUND), LENGTH + 2.0)
opening = s3d.at(opening, z=-1.0)
s3d.cut(body, opening)
slot = s3d.extrude("Radial slot", s3d.rect(SLOT_WIDTH, SLOT_DEPTH + 1.0), LENGTH + 2.0)
top_slots = s3d.at(s3d.copy(slot), on=s3d.grid(2, 1, 30.0).move(y=26.0), z=-1.0)
bottom_slots = s3d.at(s3d.copy(slot), on=s3d.grid(2, 1, 30.0).move(y=-26.0), z=-1.0)
side_slots = s3d.at(s3d.copy(slot), on=s3d.grid(2, 1, 30.0).move(y=26.0).turn(rz=90), z=-1.0)
other_side_slots = s3d.at(slot, on=s3d.grid(2, 1, 30.0).move(y=-26.0).turn(rz=90), z=-1.0)
s3d.cut(body, top_slots, bottom_slots, side_slots, other_side_slots)
s3d.hole(body, CORNER_HOLE_RADIUS * 2, on=s3d.grid(2, 2, 50.0, 50.0))
s3d.hole(body, INNER_HOLE_RADIUS * 2, on=s3d.grid(2, 2, 30.0, 30.0))
s3d.chamfer(body, BEVEL_SIZE, angle=25.0)