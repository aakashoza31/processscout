import sand3d as s3d
LENGTH = 3000
HEIGHT = 1500
DEPTH = 1500
BAR = 30
HALF_BAR = BAR / 2

beams = []
def beam(start, end):
    delta = [abs(b - a) for a, b in zip(start, end)]
    axis = delta.index(max(delta))
    size = [BAR if i != axis else delta[i] for i in range(3)]
    center = [(a + b) / 2 for a, b in zip(start, end)]
    ob = s3d.box("beam", *size)
    z = HALF_BAR if axis == 2 else center[2]
    ob = s3d.at(ob, x=center[0] - LENGTH / 2, y=center[1] - DEPTH / 2, z=z)
    beams.append(ob)

for x in (0, LENGTH, LENGTH / 2):
    for y in (0, DEPTH):
        beam((x, y, 0), (x, y, HEIGHT))
for z in (0, HEIGHT):
    for y in (0, DEPTH):
        beam((0, y, z), (LENGTH, y, z))
    for x in (0, LENGTH, LENGTH / 2):
        beam((x, 0, z), (x, DEPTH, z))

INNER_LEFT = 430
INNER_LEFT_INSET = 460
INNER_RIGHT_INSET = 1040
INNER_RIGHT = 1070
INNER_BOTTOM = 60
INNER_TOP = 1140
OUTER_INSET = 30
RAIL_Z = 1170
for y in (OUTER_INSET, DEPTH - OUTER_INSET):
    beam((INNER_LEFT, y, INNER_TOP), (INNER_LEFT, y, INNER_BOTTOM))
    beam((INNER_LEFT_INSET, y, INNER_TOP), (INNER_LEFT_INSET, y, INNER_BOTTOM))
    beam((INNER_RIGHT_INSET, y, INNER_TOP), (INNER_RIGHT_INSET, y, INNER_BOTTOM))
    beam((INNER_RIGHT, y, INNER_TOP), (INNER_RIGHT, y, INNER_BOTTOM))
    beam((INNER_LEFT, y, RAIL_Z), (LENGTH / 2 - BAR, y, RAIL_Z))
    beam((LENGTH / 2 + BAR, y, RAIL_Z), (INNER_RIGHT, y, RAIL_Z))
    beam((INNER_LEFT_INSET, y, INNER_BOTTOM), (INNER_RIGHT_INSET, y, INNER_BOTTOM))
    beam((INNER_LEFT_INSET, y, INNER_TOP), (INNER_RIGHT_INSET, y, INNER_TOP))

frame = beams[0]
s3d.join(frame, *beams[1:])
